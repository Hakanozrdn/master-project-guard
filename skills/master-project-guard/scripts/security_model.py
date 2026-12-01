"""Master Project Guard records: format validation, not a vulnerability scanner."""

from __future__ import annotations

import json
import os
import stat
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
PROFILES = ("php-mysql", "web-api", "mobile-api", "static-site")
STATUSES = {"NOT_REVIEWED", "PASS", "FAIL", "BLOCKED", "NOT_APPLICABLE"}
TITLES = (
    "Sağlam kimlik doğrulama",
    "Gizli API anahtarlarını koruma",
    "Veritabanı yetkisi ve veri sahipliği",
    "HTTPS zorunluluğu",
    "Parolaları uygun algoritmayla özetleme",
    "Sunucuda girdi doğrulama",
    "XSS korunması ve çıktı kodlama",
    "Güvenlik olaylarını kaydetme ve izleme",
    "Yönetim yollarında yetki denetimi",
    "Parametreli SQL sorguları",
    "Ortam değişkenlerinde istemci ve sunucu ayrımı",
    "İstek ve kaynak kullanım sınırları",
    "CORS politikasını sınırlandırma",
    "Güvenlik başlıkları",
    "Oturum çerezlerini koruma",
    "CSRF korunması",
    "Süreli ve tek kullanımlık parola sıfırlama",
    "Dosya yüklemelerinde tür, boyut ve içerik denetimi",
    "Fiyat, ödeme ve webhook doğrulama",
    "Üretimde debug ve hata ayrıntılarını kapatma",
    "Açığı bulunan bağımlılıkları güncelleme",
    "Kullanılmayan bağımlılıkları kaldırma",
    "Dışarıya açık hassas dosyaları engelleme",
    "Git geçmişinde sır taraması",
    "Sızan anahtarları iptal etme ve değiştirme",
    "Bütüncül güvenlik incelemesi",
    "Korumaları test etme, tekrar test ve raporlama",
)
CONTROL_IDS = tuple(f"SEC-{number:02d}" for number in range(1, 28))
DISCLAIMER = (
    "Bu araç kayıtların biçimini ve tamamlanmasını denetler. Kanıtların doğruluğunu, "
    "testlerin gerçekten çalıştırıldığını veya uygulamanın güvenli olduğunu doğrulamaz."
)
MAX_RECORD_BYTES = 2 * 1024 * 1024
PLACEHOLDERS = {
    "todo", "tbd", "placeholder", "example", "örnek", "ornek", "test", "test passed",
    "pending", "n/a", "na", "none", "null", "unknown", "bilinmiyor", "belirlenecek",
    "doldur", "doldurulacak", "...", "-", "your name", "ad soyad", "reviewer",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def meaningful(value: Any, minimum: int = 3) -> bool:
    if not isinstance(value, str):
        return False
    text = value.strip()
    lowered = text.casefold()
    return (
        len(text) >= minimum
        and lowered not in PLACEHOLDERS
        and not lowered.startswith(("todo:", "tbd:", "placeholder:", "<", "[doldur"))
    )


def valid_timestamp(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return stamp.tzinfo is not None and stamp <= datetime.now(timezone.utc) + timedelta(minutes=5)


def resolve_project_root(raw: str | Path) -> Path:
    supplied = Path(raw).expanduser()
    if ".." in supplied.parts:
        raise ValueError("Proje yolu '..' bileşeni içeremez; açık bir proje yolu kullanın.")
    absolute = supplied.absolute()
    if any(part.is_symlink() for part in (absolute, *absolute.parents)):
        raise ValueError("Proje kökü veya üst dizinleri sembolik bağlantı olamaz.")
    root = supplied.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Proje kökü mevcut bir dizin olmalıdır.")
    return root


def read_record(path: Path) -> Any:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Normal dosya bekleniyor: {path.name}")
    def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Yinelenen JSON alanı: {key}")
            result[key] = value
        return result
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(descriptor, "r", encoding="utf-8") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_RECORD_BYTES:
            raise ValueError(f"Normal ve en fazla 2 MiB boyutunda kayıt bekleniyor: {path.name}")
        return json.load(stream, object_pairs_hook=unique_object)


def initial_controls() -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "controls": [
            {
                "id": control_id,
                "title": title,
                "status": "NOT_REVIEWED",
                "rationale": "",
                "evidence": [],
                "tests": [],
                "checked_at": "",
                "reviewer": "",
            }
            for control_id, title in zip(CONTROL_IDS, TITLES)
        ],
    }


def validate_project(project: Any) -> list[str]:
    errors = []
    if not isinstance(project, dict):
        return ["project.json bir JSON nesnesi olmalıdır."]
    if type(project.get("schema_version")) is not int or project["schema_version"] != SCHEMA_VERSION:
        errors.append("project.json: schema_version 1 olmalıdır.")
    if not meaningful(project.get("project_name"), 2):
        errors.append("project.json: anlamlı project_name gereklidir.")
    if project.get("profile") not in PROFILES:
        errors.append("project.json: profile desteklenmiyor.")
    if not valid_timestamp(project.get("created_at")):
        errors.append("project.json: created_at saat dilimi içeren geçerli geçmiş ISO-8601 tarih olmalıdır.")
    return errors


def validate_controls(document: Any) -> tuple[list[str], list[str], dict[str, int]]:
    errors: list[str] = []
    blockers: list[str] = []
    counts = {status: 0 for status in sorted(STATUSES)}
    if not isinstance(document, dict):
        return ["controls.json bir JSON nesnesi olmalıdır."], blockers, counts
    if type(document.get("schema_version")) is not int or document["schema_version"] != SCHEMA_VERSION:
        errors.append("controls.json: schema_version 1 olmalıdır.")
    controls = document.get("controls")
    if not isinstance(controls, list):
        return errors + ["controls bir liste olmalıdır."], blockers, counts
    if len(controls) != 27:
        errors.append(f"Tam 27 kontrol gereklidir; mevcut: {len(controls)}.")
    seen: set[str] = set()
    required = {"id", "title", "status", "rationale", "evidence", "tests", "checked_at", "reviewer"}
    for position, control in enumerate(controls, 1):
        if not isinstance(control, dict):
            errors.append(f"Kontrol {position}: nesne bekleniyor.")
            continue
        control_id = control.get("id")
        label = control_id if isinstance(control_id, str) else f"Kontrol {position}"
        missing = required - control.keys()
        if missing:
            errors.append(f"{label}: eksik alanlar: {', '.join(sorted(missing))}.")
        if control_id not in CONTROL_IDS:
            errors.append(f"{label}: geçersiz kontrol kimliği.")
        elif control_id in seen:
            errors.append(f"{label}: yinelenen kontrol kimliği.")
        else:
            seen.add(control_id)
        status = control.get("status")
        if not isinstance(status, str) or status not in STATUSES:
            errors.append(f"{label}: geçersiz status.")
            continue
        counts[status] += 1
        if not meaningful(control.get("title")):
            errors.append(f"{label}: anlamlı title gereklidir.")
        for field in ("rationale", "checked_at", "reviewer"):
            if not isinstance(control.get(field), str):
                errors.append(f"{label}: {field} metin olmalıdır.")
        evidence = control.get("evidence")
        tests = control.get("tests")
        if not isinstance(evidence, list):
            errors.append(f"{label}: evidence liste olmalıdır.")
            evidence = []
        if not isinstance(tests, list):
            errors.append(f"{label}: tests liste olmalıdır.")
            tests = []
        for index, item in enumerate(evidence, 1):
            if not isinstance(item, dict) or not meaningful(item.get("reference"), 6) or not meaningful(item.get("observation"), 12):
                errors.append(f"{label}: evidence[{index}] somut reference ve observation içermelidir.")
        for index, item in enumerate(tests, 1):
            if not isinstance(item, dict) or not meaningful(item.get("name"), 6) or item.get("result") not in ("PASS", "FAIL", "NOT_RUN"):
                errors.append(f"{label}: tests[{index}] geçerli name/result içermelidir.")
                continue
            if item["result"] != "NOT_RUN" and not meaningful(item.get("evidence"), 6):
                errors.append(f"{label}: tests[{index}] çalıştırılmış test için evidence gereklidir.")
        if status in {"NOT_REVIEWED", "FAIL", "BLOCKED"}:
            blockers.append(f"{label}: {status}")
        if status in {"FAIL", "BLOCKED"} and not meaningful(control.get("rationale"), 12):
            errors.append(f"{label}: açık sorun için somut rationale gereklidir.")
        if status in {"PASS", "NOT_APPLICABLE"}:
            if not meaningful(control.get("rationale"), 12):
                errors.append(f"{label}: tamamlanan kontrol için somut rationale gereklidir.")
            if not evidence:
                errors.append(f"{label}: tamamlanan kontrol için en az bir kanıt gereklidir.")
            if not meaningful(control.get("reviewer"), 2):
                errors.append(f"{label}: reviewer gereklidir.")
            if not valid_timestamp(control.get("checked_at")):
                errors.append(f"{label}: checked_at saat dilimli geçerli geçmiş ISO-8601 tarih olmalıdır.")
        if status == "PASS":
            if not tests:
                errors.append(f"{label}: PASS için en az bir doğrulama testi gereklidir.")
            elif any(not isinstance(test, dict) or test.get("result") != "PASS" for test in tests):
                errors.append(f"{label}: PASS durumundaki kontrolün tüm kayıtlı testleri PASS olmalıdır.")
        if status == "NOT_APPLICABLE" and any(isinstance(test, dict) and test.get("result") == "FAIL" for test in tests):
            errors.append(f"{label}: NOT_APPLICABLE kaydı başarısız doğrulama testi içeremez.")
    missing_ids = set(CONTROL_IDS) - seen
    if missing_ids:
        errors.append(f"Eksik kontroller: {', '.join(sorted(missing_ids))}.")
    return errors, blockers, counts

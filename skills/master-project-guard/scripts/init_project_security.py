#!/usr/bin/env python3
"""Create untouched security records for an existing project; dry run by default."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys

from security_model import DISCLAIMER, PROFILES, SCHEMA_VERSION, initial_controls, meaningful, resolve_project_root, utc_now


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Projeye 27 maddelik güvenlik kayıtlarını ekle; varsayılan yalnızca önizlemedir.")
    parser.add_argument("--project-root", required=True, help="Mevcut proje dizini")
    parser.add_argument("--profile", required=True, choices=PROFILES)
    parser.add_argument("--project-name", required=True)
    parser.add_argument("--apply", action="store_true", help="Yeni .security dizinini gerçekten oluştur")
    return parser.parse_args()


def report_text(project_name: str, profile: str) -> str:
    safe_name = project_name.replace("\n", " ").replace("\r", " ")
    return f"""# Güvenlik inceleme raporu — {safe_name}

Profil: `{profile}`

## İncelemenin durumu

Henüz güvenlik incelemesi veya uygulama testi yapılmadı. Bütün kontroller
`NOT_REVIEWED` durumunda başlatıldı. Başlatma işlemi mevcut uygulama kodunu değiştirmez.

## Kapsam

- İncelenen commit / sürüm:
- Test ortamı ve kapsam:
- İnceleyen:
- İnceleme tarihi:

## Bulgular ve düzeltmeler

Her bulguyu `SEC-01`–`SEC-27` kimliğiyle kaydedin. Etki, etkilenen dosya/rota,
düzeltme ve tekrar test kanıtını ekleyin. Gerçek anahtar, parola veya kullanıcı
verisini rapora koymayın.

## Kanıt ve yayın kararı

Karar kaydı `.security/controls.json` içindedir. `PASS`, gerçek doğrulama kanıtı;
`NOT_APPLICABLE`, gerekçeli kapsam kararı gerektirir. Diğer durumlar yayın hazırlığı
incelemesinin tamamlanmasını engeller. Otomatik dağıtım engeli için CI kontrolü ve
dağıtım bağımlılığı ayrıca yapılandırılmalıdır.
Test komutları bu kayıtlardan otomatik çalıştırılmaz.

{DISCLAIMER}

## Kalan işler

Henüz değerlendirilmemiş 27 kontrolü proje özelliklerine göre inceleyin.
"""


def main() -> int:
    args = parse_args()
    try:
        if not meaningful(args.project_name, 2) or len(args.project_name) > 160 or any(ord(c) < 32 for c in args.project_name):
            raise ValueError("Proje adı 2–160 karakterlik anlamlı tek satır olmalıdır.")
        root = resolve_project_root(args.project_root)
        target = root / ".security"
        if target.exists() or target.is_symlink():
            raise ValueError(".security zaten mevcut; hiçbir dosyanın üzerine yazılmadı.")
        project = {
            "schema_version": SCHEMA_VERSION,
            "project_name": args.project_name,
            "profile": args.profile,
            "created_at": utc_now(),
        }
        payloads = {
            "project.json": json.dumps(project, ensure_ascii=False, indent=2) + "\n",
            "controls.json": json.dumps(initial_controls(), ensure_ascii=False, indent=2) + "\n",
            "REPORT.md": report_text(args.project_name, args.profile),
        }
        if not args.apply:
            print("ÖNİZLEME: hiçbir dosya yazılmadı. Oluşturulacak kayıtlar:")
            for filename in payloads:
                print(f"  .security/{filename}")
            print("27 kontrol NOT_REVIEWED başlayacak. Yazmak için --apply ekleyin.")
            return 0
        # mkdir(exist_ok=False) reserves the destination; exclusive file creation
        # never replaces existing files. The marker prevents an interrupted run
        # from being treated as complete by the gate. All payloads are prepared first.
        target.mkdir(mode=0o700, exist_ok=False)
        marker = target / ".INIT_INCOMPLETE"
        with marker.open("x", encoding="utf-8") as stream:
            stream.write("Başlatma tamamlanmadı; kayıtları incelemeden kullanmayın.\n")
            stream.flush()
            os.fsync(stream.fileno())
        for filename, contents in payloads.items():
            if target.is_symlink() or target.resolve() != target:
                raise ValueError("Güvenlik dizininin yolu değişti; yazma durduruldu.")
            with (target / filename).open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(contents)
                stream.flush()
                os.fsync(stream.fileno())
        marker.unlink()
        print("Oluşturuldu: .security/project.json, .security/controls.json, .security/REPORT.md")
        print("27 kontrol NOT_REVIEWED. Uygulama üzerinde güvenlik testi çalıştırılmadı.")
        print(DISCLAIMER)
        return 0
    except (OSError, ValueError) as error:
        print(f"HATA: {error}", file=sys.stderr)
        print("Kayıtlar kısmen oluşmuşsa .INIT_INCOMPLETE işaretini incelemeden kaldırmayın.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

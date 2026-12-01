#!/usr/bin/env python3
"""Validate the completion ledger. Never run tests or trust it as a scanner."""

from __future__ import annotations

import argparse
import json
import sys

from security_model import DISCLAIMER, read_record, resolve_project_root, validate_controls, validate_project


def main() -> int:
    parser = argparse.ArgumentParser(description="27 maddelik güvenlik kayıtlarının biçimini ve tamamlanmasını denetle.")
    parser.add_argument("--project-root", required=True, help=".security kayıtlarını içeren proje dizini")
    parser.add_argument("--json", action="store_true", help="Makine tarafından okunabilir JSON çıktı üret")
    args = parser.parse_args()
    errors: list[str] = []
    blockers: list[str] = []
    counts: dict[str, int] = {}
    try:
        root = resolve_project_root(args.project_root)
        security_dir = root / ".security"
        if security_dir.is_symlink() or not security_dir.is_dir():
            raise ValueError(".security mevcut normal bir dizin olmalıdır.")
        if (security_dir / ".INIT_INCOMPLETE").exists() or (security_dir / ".INIT_INCOMPLETE").is_symlink():
            raise ValueError("Başlatma tamamlanmadı: .INIT_INCOMPLETE mevcut.")
        project = read_record(security_dir / "project.json")
        controls = read_record(security_dir / "controls.json")
        errors.extend(validate_project(project))
        control_errors, blockers, counts = validate_controls(controls)
        errors.extend(control_errors)
    except (OSError, ValueError, TypeError) as error:
        errors.append(str(error))
    exit_code = 2 if errors else (1 if blockers else 0)
    result = {
        "gate": "INVALID" if errors else ("BLOCKED" if blockers else "PASS"),
        "exit_code": exit_code,
        "counts": counts,
        "errors": errors,
        "blockers": blockers,
        "scope": "record_completeness_only",
        "notice": DISCLAIMER,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Kayıt kapısı: {result['gate']}")
        if counts:
            print(" | ".join(f"{key}: {value}" for key, value in counts.items()))
        for error in errors:
            print(f"Biçim hatası: {error}")
        for blocker in blockers:
            print(f"Yayın incelemesinde açık kontrol: {blocker}")
        print(DISCLAIMER)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())

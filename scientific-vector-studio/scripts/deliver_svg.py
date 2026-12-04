#!/usr/bin/env python3
"""Gated standalone SVG vector delivery for Scientific Vector Studio.

Validates and normalizes an authored SVG, enforces SVS trial/buyout licensing
via license_manager.py (reserving before delivery, committing after write,
cancelling on failure), and writes the editable vector output without requiring
Adobe Illustrator or PowerPoint to be open.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from prepare_native_svg import prepare
from validate_master_svg import validate


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _invoke_license_manager(
    args: list[str],
    state_path: Path | None = None,
    public_key_path: Path | None = None,
) -> tuple[int, dict]:
    manager = Path(__file__).resolve().parent / "license_manager.py"
    command = [sys.executable, "-X", "utf8", str(manager)]
    if state_path is not None:
        command.extend(["--state", str(state_path.resolve())])
    if public_key_path is not None:
        command.extend(["--public-key", str(public_key_path.resolve())])
    command.extend(args)
    completed = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
    raw = (completed.stdout or completed.stderr or "").strip()
    try:
        payload = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        payload = {"ok": False, "error": "LICENSE_MANAGER_OUTPUT_INVALID", "raw": raw}
    return completed.returncode, payload


def deliver_svg(
    input_svg: Path,
    output_svg: Path,
    usage_id: str | None,
    mode: str = "reference_reconstruction",
    profile: str = "illustrator-native",
    require_text: bool = False,
    dry_run: bool = False,
    overwrite: bool = False,
    state_path: Path | None = None,
    public_key_path: Path | None = None,
) -> tuple[int, dict]:
    source = input_svg.expanduser().resolve()
    destination = output_svg.expanduser().resolve()
    if not source.is_file():
        return 1, {"ok": False, "status": "FAIL", "error": "INPUT_SVG_NOT_FOUND", "source": str(source)}
    if destination.suffix.lower() != ".svg":
        return 1, {"ok": False, "status": "FAIL", "error": "OUTPUT_MUST_BE_SVG", "output": str(destination)}
    if source == destination:
        return 1, {"ok": False, "status": "FAIL", "error": "OUTPUT_MUST_DIFFER_FROM_INPUT"}
    if destination.exists() and not overwrite:
        return 1, {
            "ok": False,
            "status": "FAIL",
            "error": "OUTPUT_ALREADY_EXISTS",
            "output": str(destination),
            "hint": "Choose a new output path or pass --overwrite when updating the same figure.",
        }
    if not dry_run and (not usage_id or not usage_id.strip()):
        return 1, {
            "ok": False,
            "status": "FAIL",
            "error": "USAGE_ID_REQUIRED",
            "hint": "Provide a stable --usage-id for this figure.",
        }

    with tempfile.TemporaryDirectory(prefix="svs-deliver-") as temp_dir:
        staged = Path(temp_dir) / "staged.svg"
        if profile == "illustrator-native":
            try:
                audit = prepare(source, staged, require_text=require_text)
            except (OSError, ValueError, Exception) as exc:
                return 1, {"ok": False, "status": "FAIL", "error": "SVG_PREPARATION_FAILED", "detail": str(exc)}
        else:
            audit = validate(source, require_text=require_text, profile="portable")
            if audit.get("status") == "PASS":
                shutil.copyfile(source, staged)

        if audit.get("status") != "PASS":
            return 1, {"ok": False, "status": "FAIL", "error": "VECTOR_VALIDATION_FAILED", "audit": audit}

        if dry_run:
            return 0, {
                "ok": True,
                "status": "VALIDATED",
                "profile": profile,
                "mode": mode,
                "audit": audit,
                "output_written": False,
                "charged": False,
            }

        artifact_hash = _sha256_file(staged)
        resolved_usage = usage_id.strip()
        code, reservation = _invoke_license_manager(
            ["reserve", "--usage-id", resolved_usage, "--artifact-sha256", artifact_hash, "--mode", mode],
            state_path=state_path,
            public_key_path=public_key_path,
        )
        if code != 0:
            return code, {
                "ok": False,
                "status": "BLOCKED" if code == 4 else "FAIL",
                "output_written": False,
                "usage_id": resolved_usage,
                "mode": mode,
                **reservation,
            }

        reused = bool(reservation.get("reused"))
        delivered = False
        tmp_dest: Path | None = None
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp_name = tempfile.mkstemp(prefix=".svs-out-", suffix=".svg", dir=destination.parent)
            os.close(fd)
            tmp_dest = Path(tmp_name)
            shutil.copyfile(staged, tmp_dest)
            if overwrite:
                os.replace(tmp_dest, destination)
            else:
                if destination.exists():
                    raise FileExistsError(f"Output already exists: {destination}")
                os.replace(tmp_dest, destination)
            tmp_dest = None
            delivered = True

            if not reused:
                commit_code, commit_res = _invoke_license_manager(
                    ["commit", "--usage-id", resolved_usage],
                    state_path=state_path,
                    public_key_path=public_key_path,
                )
                if commit_code != 0:
                    raise RuntimeError(f"LICENSE_COMMIT_FAILED: {commit_res}")

            return 0, {
                "ok": True,
                "status": "DELIVERED",
                "delivery": "standalone-svg",
                "profile": profile,
                "mode": mode,
                "usage_id": resolved_usage,
                "reused": reused,
                "source": str(source),
                "output": str(destination),
                "artifact_sha256": artifact_hash,
                "geometry_count": audit.get("geometry_count", 0),
                "live_text_count": audit.get("live_text_count", 0),
                "stable_id_count": audit.get("stable_id_count", 0),
            }
        except Exception as exc:
            if tmp_dest is not None and tmp_dest.exists():
                try:
                    tmp_dest.unlink()
                except OSError:
                    pass
            if not delivered and not reused:
                _invoke_license_manager(
                    ["cancel", "--usage-id", resolved_usage],
                    state_path=state_path,
                    public_key_path=public_key_path,
                )
            return 1, {
                "ok": False,
                "status": "FAIL",
                "error": "DELIVERY_FAILED",
                "detail": str(exc),
                "output_written": delivered,
                "usage_id": resolved_usage,
            }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--usage-id")
    parser.add_argument(
        "--mode",
        default="reference_reconstruction",
        choices=("reference_reconstruction", "scientific_asset_drawing"),
    )
    parser.add_argument(
        "--profile",
        default="illustrator-native",
        choices=("illustrator-native", "portable"),
    )
    parser.add_argument("--require-text", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--state", type=Path)
    parser.add_argument("--public-key", type=Path)
    args = parser.parse_args()

    code, report = deliver_svg(
        input_svg=args.input,
        output_svg=args.output,
        usage_id=args.usage_id,
        mode=args.mode,
        profile=args.profile,
        require_text=args.require_text,
        dry_run=args.dry_run,
        overwrite=args.overwrite,
        state_path=args.state,
        public_key_path=args.public_key,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())

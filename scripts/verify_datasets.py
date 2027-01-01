#!/usr/bin/env python3
"""Verify SHA-256 checksums, byte sizes, JSON/CSV structure, and optional live parity."""
import argparse
import csv
import hashlib
import io
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def sha256_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="Also verify byte-for-byte parity against timedmock.com/data/*")
    args = ap.parse_args()

    pkg = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    errors = []
    for res in pkg["resources"]:
        path = ROOT / res["path"]
        if not path.exists():
            errors.append(f"Missing file: {res['path']}")
            continue
        raw = path.read_bytes()
        if len(raw) != res["bytes"]:
            errors.append(f"Byte size mismatch for {res['path']}: got {len(raw)}, expected {res['bytes']}")
        digest = sha256_bytes(raw)
        if digest != res["hash"]:
            errors.append(f"SHA-256 mismatch for {res['path']}: got {digest}, expected {res['hash']}")
        if res["format"] == "json":
            try:
                json.loads(raw.decode("utf-8"))
            except Exception as exc:
                errors.append(f"Invalid JSON in {res['path']}: {exc}")
        elif res["format"] == "csv":
            rows = list(csv.reader(io.StringIO(raw.decode("utf-8"))))
            data_rows = max(0, len(rows) - 1)
            if data_rows != res["rowCount"]:
                errors.append(f"CSV rowCount mismatch for {res['path']}: got {data_rows}, expected {res['rowCount']}")
        if args.live:
            req = urllib.request.Request(res["liveDownloadUrl"], headers={"User-Agent": "us-career-exam-open-datasets-verifier/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=20) as resp:
                    live_raw = resp.read()
                if sha256_bytes(live_raw) != digest:
                    errors.append(f"Live parity mismatch for {res['liveDownloadUrl']}")
            except Exception as exc:
                errors.append(f"Live fetch failed for {res['liveDownloadUrl']}: {exc}")

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1
    print(f"OK: verified {len(pkg['resources'])} resources in datapackage.json" + (" (+ live parity)" if args.live else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

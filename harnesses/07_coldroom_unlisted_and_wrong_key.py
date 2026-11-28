#!/usr/bin/env python3
"""Harness 07: Black-box ColdRoom-Verifier unlisted file injection & wrong authority pin (both exit 2)."""
import argparse, json, subprocess, sys, tempfile, zipfile
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dist", type=Path, required=True)
    p.add_argument("--authority-sha256", required=True)
    args = p.parse_args()
    with tempfile.TemporaryDirectory(prefix="supranon-h07-") as td:
        tmp = Path(td)
        with zipfile.ZipFile(args.dist / "Supranon-v2.2-ColdRoom-Verifier.zip") as zf:
            verifier = tmp / "verify_release.py"
            verifier.write_bytes(zf.read("Supranon-v2.2-ColdRoom-Verifier/verify_release.py"))
        def invoke(pin):
            c = subprocess.run([sys.executable, "-I", "-B", "-S", str(verifier), "--dist", str(args.dist), "--authority-sha256", pin], capture_output=True, text=True, cwd=tmp, timeout=300)
            return c.returncode, json.loads(c.stdout)
        wrong_pin = ("0" if args.authority_sha256[0] != "0" else "1") + args.authority_sha256[1:]
        rc_key, _ = invoke(wrong_pin)
        extra = args.dist / "UNLISTED_PROBE.txt"
        try:
            extra.write_bytes(b"adversarial unlisted file\n")
            rc_unlisted, _ = invoke(args.authority_sha256)
        finally:
            if extra.exists(): extra.unlink()
    passed = (rc_key == 2 and rc_unlisted == 2)
    print(json.dumps({"harness": "07_coldroom_unlisted_and_wrong_key", "passed": passed, "wrong_key_exit": rc_key, "unlisted_exit": rc_unlisted}, indent=2))
    raise SystemExit(0 if passed else 1)

if __name__ == "__main__":
    main()

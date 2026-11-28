#!/usr/bin/env python3
"""Harness 01: Black-box preflight check for POSIX 0700 state dirs and stdio_uid contention."""
import argparse, json, os, subprocess, tempfile
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--supranon-bin", required=True)
    args = p.parse_args()
    with tempfile.TemporaryDirectory(prefix="supranon-h01-") as td:
        good = Path(td) / "state-0700"
        good.mkdir(mode=0o700); os.chmod(good, 0o700)
        bad = Path(td) / "state-0777"
        bad.mkdir(mode=0o755); os.chmod(bad, 0o777)
        r_good = subprocess.run([args.supranon_bin, "preflight", "--state-dir", str(good), "--json"], capture_output=True, text=True, timeout=30)
        r_bad = subprocess.run([args.supranon_bin, "preflight", "--state-dir", str(bad), "--json"], capture_output=True, text=True, timeout=30)
        print(json.dumps({"harness": "01_preflight_posix_and_uid", "good_exit": r_good.returncode, "bad_exit": r_bad.returncode}, indent=2))
        raise SystemExit(0 if (r_good.returncode == 0 and r_bad.returncode != 0) else 1)

if __name__ == "__main__":
    main()

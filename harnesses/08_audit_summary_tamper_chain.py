#!/usr/bin/env python3
"""Harness 08: Black-box audit-summary verification against a clean vs 1-byte-mutated receipt chain."""
import argparse, json, subprocess, tempfile
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--supranon-bin", required=True)
    p.add_argument("--receipt-chain", type=Path, required=True)
    p.add_argument("--pubkey", type=Path, required=True)
    args = p.parse_args()
    with tempfile.TemporaryDirectory(prefix="supranon-h08-") as td:
        tampered = Path(td) / "tampered_chain.jsonl"
        data = bytearray(args.receipt_chain.read_bytes())
        data[len(data) // 2] ^= 0x01
        tampered.write_bytes(data)
        r_clean = subprocess.run([args.supranon_bin, "audit-summary", "--chain", str(args.receipt_chain), "--pubkey", str(args.pubkey)], capture_output=True, text=True, timeout=30)
        r_bad = subprocess.run([args.supranon_bin, "audit-summary", "--chain", str(tampered), "--pubkey", str(args.pubkey)], capture_output=True, text=True, timeout=30)
    passed = (r_clean.returncode == 0 and r_bad.returncode != 0)
    print(json.dumps({"harness": "08_audit_summary_tamper_chain", "passed": passed, "clean_exit": r_clean.returncode, "tampered_exit": r_bad.returncode}, indent=2))
    raise SystemExit(0 if passed else 1)

if __name__ == "__main__":
    main()

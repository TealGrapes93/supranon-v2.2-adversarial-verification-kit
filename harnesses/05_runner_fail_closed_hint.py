#!/usr/bin/env python3
"""Harness 05: Black-box runner fail-closed exit (125) and remediation hint verification."""
import argparse, json, subprocess

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--supranon-bin", required=True)
    args = p.parse_args()
    proc = subprocess.run([args.supranon_bin, "run", "--policy", "/nonexistent/policy.json", "--", "/bin/true"], capture_output=True, text=True, timeout=20)
    passed = proc.returncode == 125 and len(proc.stderr.strip()) > 0
    print(json.dumps({"harness": "05_runner_fail_closed_hint", "passed": passed, "exit_code": proc.returncode, "stderr": proc.stderr.strip()}, indent=2))
    raise SystemExit(0 if passed else 1)

if __name__ == "__main__":
    main()

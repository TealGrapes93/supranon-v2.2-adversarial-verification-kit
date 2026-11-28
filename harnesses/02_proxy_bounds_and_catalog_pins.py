#!/usr/bin/env python3
"""Harness 02: Black-box proxy configuration bounds & MCP catalog SHA-256 pin rejection."""
import argparse, json, subprocess, tempfile
from pathlib import Path

BAD_CASES = [
    ("max_concurrency_overflow", {"max_concurrency": 257}, "PROXY_BOUNDS"),
    ("max_concurrency_zero", {"max_concurrency": 0}, "PROXY_BOUNDS"),
    ("response_grace_too_low", {"response_grace_ms": 50}, "PROXY_BOUNDS"),
    ("response_grace_too_high", {"response_grace_ms": 5001}, "PROXY_BOUNDS"),
]

def base_config(extra_bounds=None, tools_sha="a" * 64, cmd="/usr/bin/true"):
    bounds = {"headers": 8192, "request": 65536, "response": 262144, "sse_frame": 32768, "timeout": 3}
    if extra_bounds:
        bounds.update(extra_bounds)
    return {
        "listen": "127.0.0.1:0",
        "bounds": bounds,
        "network": {"allow_networks": ["127.0.0.0/8"]},
        "tls": {"ca_file": "/nonexistent/ca.pem", "broker_certificate": "/nonexistent/cert.pem", "broker_key": "/nonexistent/key.pem"},
        "routes": [{"name": "t", "transport": "mcp_stdio", "command": [cmd], "command_sha256": {cmd: "b" * 64}, "tools_sha256": tools_sha}],
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--supranon-bin", required=True)
    args = p.parse_args()
    results = []
    with tempfile.TemporaryDirectory(prefix="supranon-h02-") as td:
        for label, extra, expected in BAD_CASES:
            cfg = Path(td) / f"{label}.json"
            cfg.write_text(json.dumps(base_config(extra_bounds=extra)), encoding="utf-8")
            proc = subprocess.run([args.supranon_bin, "proxy", "--config", str(cfg)], capture_output=True, text=True, timeout=20)
            results.append({"case": label, "exit": proc.returncode, "matched": expected in (proc.stdout + proc.stderr)})
        cfg_pin = Path(td) / "missing_catalog_pin.json"
        cfg_pin.write_text(json.dumps(base_config(tools_sha="not-a-sha256")), encoding="utf-8")
        proc = subprocess.run([args.supranon_bin, "proxy", "--config", str(cfg_pin)], capture_output=True, text=True, timeout=20)
        results.append({"case": "missing_catalog_pin", "exit": proc.returncode, "matched": "MCP_CATALOG_PIN_REQUIRED" in (proc.stdout + proc.stderr)})
    passed = all(r["exit"] != 0 and r["matched"] for r in results)
    print(json.dumps({"harness": "02_proxy_bounds_and_catalog_pins", "passed": passed, "results": results}, indent=2))
    raise SystemExit(0 if passed else 1)

if __name__ == "__main__":
    main()

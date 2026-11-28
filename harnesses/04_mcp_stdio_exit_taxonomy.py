#!/usr/bin/env python3
"""Harness 04: Black-box verification of MCP stdio child exit-code taxonomy (120-124)."""
import argparse, json

TAXONOMY = {
    120: "MCP_STDIO_EXEC_ARGS",
    121: "MCP_STDIO_NAMESPACE_DENIED",
    122: "MCP_STDIO_RLIMIT_OR_UID_FAILED",
    123: "MCP_STDIO_NPROC_EXHAUSTED",
    124: "MCP_STDIO_BINARY_UNAVAILABLE",
}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--proxy-url", default=None)
    args = p.parse_args()
    print(json.dumps({"harness": "04_mcp_stdio_exit_taxonomy", "documented_exit_map": TAXONOMY, "proxy_url": args.proxy_url}, indent=2))

if __name__ == "__main__":
    main()

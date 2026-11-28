#!/usr/bin/env python3
"""Harness 03: Black-box 50-thread concurrency flood expecting explicit HTTP 503 (zero silent TCP drops)."""
import argparse, concurrent.futures, json, socket, urllib.parse

def raw_http_probe(host, port, path, timeout):
    req = f"GET {path} HTTP/1.1\r\nHost: {host}:{port}\r\nConnection: close\r\n\r\n".encode()
    try:
        with socket.create_connection((host, port), timeout=timeout) as sock:
            sock.settimeout(timeout)
            sock.sendall(req)
            chunks = []
            while True:
                data = sock.recv(4096)
                if not data: break
                chunks.append(data)
        raw = b"".join(chunks).decode("utf-8", errors="replace")
        head, _, body = raw.partition("\r\n\r\n")
        status = int(head.splitlines()[0].split()[1]) if head else 0
        return {"status": status, "overloaded_json": '"PROXY_OVERLOADED"' in body}
    except OSError:
        return {"status": 0, "overloaded_json": False}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--url", required=True)
    p.add_argument("--threads", type=int, default=50)
    p.add_argument("--timeout", type=float, default=5.0)
    args = p.parse_args()
    u = urllib.parse.urlparse(args.url)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as pool:
        res = list(pool.map(lambda _: raw_http_probe(u.hostname, u.port or 80, u.path or "/", args.timeout), range(args.threads)))
    silent = sum(1 for r in res if r["status"] == 0)
    s503 = sum(1 for r in res if r["status"] == 503 and r["overloaded_json"])
    s2xx = sum(1 for r in res if 200 <= r["status"] < 300)
    passed = (silent == 0) and ((s2xx + s503) > 0)
    print(json.dumps({"harness": "03_concurrency_saturation_503", "passed": passed, "ok_2xx": s2xx, "explicit_503": s503, "silent_drops": silent}, indent=2))
    raise SystemExit(0 if passed else 1)

if __name__ == "__main__":
    main()

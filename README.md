# Supranon v2.2 — Public Adversarial Verification Kit

Black-box fault-injection harnesses, offline cryptographic pin verification, real ColdRoom negative-control evidence, and pre-seal engineering Field Notes pinned directly to the sealed **Supranon v2.2** release.

## Sealed v2.2 Cryptographic Pins

| Artifact / Anchor | SHA-256 |
| :--- | :--- |
| `Supranon-v2.2-Linux-x86_64.zip` | `d0b90173330443ca611a1008106516446d481ef12d1da14a95f5ec081165dba8` |
| `Supranon-v2.2-Win64.zip` | `61688838c48a8f0189c87ccfdaaa1063e0aee8c02dac53bbe1bd094c4e49020e` |
| `Supranon-v2.2-ColdRoom-Verifier.zip` | `d5ea3b343234e8e7685154e2ec2fab1fe0fc2f17eb3fbb12b574919ee13a8494` |
| `Supranon-v2.2-GlassRoom-ResearchPack.zip` | `8d5f5943f1b0b3800dd38aca041f57acd944670602db49162866c594315f81d1` |
| `SIGNED_RELEASE_SHA256SUMS.json` | `b3daf377f99005a006480f27cc9a4f91346ef2f2174afb27e42b7efc34dc47cd` |
| `release-authority-ed25519-2026.pub` | `465e04da52bde3ca4af40a97c527c519b44e5ba10d513e13b16f769f6ab443e3` |

## 8 Black-Box Adversarial Harnesses (`harnesses/`)

1. **`01_preflight_posix_and_uid.py`** — Verifies `supranon preflight --json` passes on POSIX `0700` state dirs and fails closed on permissive (`0777`) or non-POSIX (`9p`/`drvfs`) mounts.
2. **`02_proxy_bounds_and_catalog_pins.py`** — Confirms out-of-range `max_concurrency` (`0`, `257`), `response_grace_ms` (`50`, `5001`), and missing 64-hex `tools_sha256` catalog pins fail closed (`PROXY_BOUNDS`, `MCP_CATALOG_PIN_REQUIRED`).
3. **`03_concurrency_saturation_503.py`** — Launches a 50-thread concurrency flood against a live proxy endpoint and asserts zero silent TCP drops (explicit `HTTP 503` + `{"error":"PROXY_OVERLOADED"}`).
4. **`04_mcp_stdio_exit_taxonomy.py`** — Documents and probes `sz-proxy-stdio-exec` child exit-code taxonomy (`120-124` -> `MCP_STDIO_*`).
5. **`05_runner_fail_closed_hint.py`** — Confirms missing/invalid policy invocation exits fail-closed (`125`) with structured stderr and remediation hint.
6. **`06_coldroom_single_bit_tamper.py`** — Runs `verify_release.py` from `Supranon-v2.2-ColdRoom-Verifier.zip`, asserting `exit 0` clean and `exit 2` after flipping 1 bit in `PHASE7_REPORT.md`.
7. **`07_coldroom_unlisted_and_wrong_key.py`** — Confirms `ColdRoom-Verifier` rejects both unlisted file injection (`exit 2`) and mismatched authority public key pin (`exit 2`).
8. **`08_audit_summary_tamper_chain.py`** — Runs `supranon audit-summary` on a pinned JSONL receipt chain vs a 1-byte-mutated copy.

## Field Notes — Two Pre-Seal UX Bugs Caught & Patched in v2.2

### 1. Silent TCP Drops Under Concurrency Saturation
- **Trigger:** Sustained concurrent proxy bursts exceeding the original hardcoded `BoundedSemaphore(8)` slot cap.
- **Original behavior:** Excess connections were dropped via `shutdown_request()` with no HTTP response or log line, surfacing as opaque TCP resets/EOF; tight per-socket timeouts could also clip in-flight responses.
- **v2.2 Fix:** Raised default `max_concurrency` to `64` (configurable `1..256` via `bounds.max_concurrency`), added `bounds.response_grace_ms` (default `1500ms`, range `100..5000ms`), and updated overload handling to emit `{"event":"proxy_overloaded","max_concurrency":...}` on stderr plus an explicit `HTTP/1.1 503 Service Unavailable` (`{"error":"PROXY_OVERLOADED"}`).

### 2. Opaque Host Environment & MCP Stdio Diagnostics
- **Trigger:** Running custody state directories on non-POSIX filesystems (`9p`/`drvfs`), `stdio_uid` process contention, or `sz-proxy-stdio-exec` child sandbox failures.
- **Original behavior:** Every child sandbox exit collapsed into a generic `MCP_STDIO_CLOSED` error, and host filesystem/UID issues surfaced mid-execution as bare exceptions without remediation guidance.
- **v2.2 Fix:** Mapped child exit codes `120-124` to five explicit `MCP_STDIO_*` error codes, added `supranon preflight` (`--state-dir`, `--proxy-config`, `--stdio-uid`, `--json`) for upfront POSIX `0700` and `/proc` UID checks, and wired `remediation_hint()` into the runner CLI entrypoint so `ValueError`/`OSError` exits print actionable `Hint:` guidance to stderr.

## Quick Offline Verification

~~~bash
python3 verify_kit.py
~~~

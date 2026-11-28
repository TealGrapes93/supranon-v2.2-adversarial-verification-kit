#!/usr/bin/env python3
"""Zero-dependency offline integrity & black-box boundary verifier for the v2.2 kit."""
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    pins = json.loads((ROOT / "RELEASE_PINS.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "KIT_MANIFEST.json").read_text(encoding="utf-8"))
    pub_sha = sha256(ROOT / pins["authority_public_key_file"])
    idx_sha = sha256(ROOT / pins["signed_index_file"])
    neg = json.loads((ROOT / "bundles/negative-control/NEGATIVE_CONTROL_RESULTS.json").read_text(encoding="utf-8"))
    checks = {
        "authority_pubkey_pin": pub_sha == pins["authority_public_key_sha256"],
        "signed_index_pin": idx_sha == pins["signed_index_sha256"],
        "kit_manifest_sha256": all((ROOT / k).is_file() and sha256(ROOT / k) == v for k, v in manifest["files"].items()),
        "negative_control_exits": [c["observed_exit"] for c in neg["controls"]] == [0, 2, 2, 2],
        "negative_control_index_pin": neg["signed_index_sha256"] == pins["signed_index_sha256"],
        "zero_internal_imports": not any(re.search(r"\b(from|import)\s+app\.custody\b", h.read_text(encoding="utf-8")) for h in sorted((ROOT / "harnesses").glob("*.py"))),
    }
    passed = all(checks.values())
    print(json.dumps({"passed": passed, "checks": checks, "signed_index_sha256": idx_sha}, indent=2))
    raise SystemExit(0 if passed else 1)

if __name__ == "__main__":
    main()

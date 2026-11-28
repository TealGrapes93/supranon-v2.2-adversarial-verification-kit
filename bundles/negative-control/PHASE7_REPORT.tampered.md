# Supranon v2.2 — Phase 7 release

GlassRoom replaces the legacy operator UI. Static-catalog custody remains the default; dynamic invariant custody and its daemonless direct runner are opt-in. Windows preserves its static userland and uses only the included, locally installed WSL2 authority for Linux enforcement.

| Distribution | Bytes | SHA-256 |
|---|---:|---|
| Supranon-v2.2-Linux-x86_64.zip | 916783522 | `d0b90173330443ca611a1008106516446d481ef12d1da14a95f5ec081165dba8` |
| Supranon-v2.2-Win64.zip | 1790114705 | `61688838c48a8f0189c87ccfdaaa1063e0aee8c02dac53bbe1bd094c4e49020e` |
| Supranon-v2.2-ColdRoom-Verifier.zip | 15705740 | `d5ea3b343234e8e7685154e2ec2fab1fe0fc2f17eb3fbb12b574919ee13a8494` |
| Supranon-v2.2-GlassRoom-ResearchPack.zip | 898518994 | `8d5f5943f1b0b3800dd38aca041f57acd944670602db49162866c594315f81d1` |

## Qualification

The exact distribution bytes are bound by the detached Ed25519 release index. The installed Linux authority and native Win64 observer passed the real connected-instrument browser gate against the production broker and retained Research Pack: eight browser checks per platform, clean console/network, verified graceful worker exit and zero owned residuals. The real Research Pack started in 525.438 seconds; its cgroup memory peak was 10737680384 bytes (a cgroup charge, not a process RSS measurement).

The final archives received fresh installed-inventory/launcher, dynamic-browser and connected Research/static-browser checks. Each live run records the independently pinned archive and manifest hashes after checking installed file bytes. A supplementary nine-check installation gate enforces exact membership, rejects real unlisted files on both platforms and passes again after removal; its runtime bindings match the live browser runs. A final OPSEC transform remapped diagnostic source paths in the v2.2 BPF copy; all allocated executable/data sections stayed identical, and its full real runner regression and teardown passed again with before/after native-input hashes. Windows embedding pins and ColdRoom provenance metadata were updated. RELEASE_QUALIFICATION.json records every changed member and the exact live-tested inputs.

The UI loads no private signing, webhook or Research Pack HMAC keys. Sixteen live broker/boundary controls passed, including twelve browser checks on the installed dynamic observer, UID 1000 / zero capabilities, root-start rejection, private-key access denial, signed daemon-side webhooks, and zero private-key filesystem probes. Static observation reads real production custody records and terminal pins; historical SHA-256 commitments are accurately identified and never presented as Ed25519 signatures. Dynamic receipts retain the native Ed25519 chain.

Fresh core, Phase 1, boundary/rate-limiter, supervisor, K8s, runner, credential-zero proxy, taint, approval/export, adoption and deployment regressions passed. The live K8s suite passed 67 checks and removed its owned cluster. The nine unified boundary controls include denial-spam rejection before SQLite writes. The original static governance code and qualification assertions were preserved. The retired legacy UI presentation is intentionally excluded from the new layout, rather than claimed to be a compatible browser route.

Kani verified seven baseline and ten dynamic harnesses; Verus verified fifteen baseline and eight dynamic proof obligations. Exact tools, production-source hashes and log hashes are in RELEASE_QUALIFICATION.json. These proofs cover the stated accounting, CEL result.interrupt bounds and grant/generation transitions; they do not prove the entire interpreter, scheduler, SQLite, FFI, cryptographic primitives or Linux kernel. Real execution covers the corresponding system boundaries.

The final formal gate checks the current sources and tool pins and preserves verified successful Kani/dynamic-Verus output where those exact inputs are unchanged; baseline Verus was rerun. Each reused proof is explicitly marked with its prior receipt hash. The report does not count reuse as a new solver execution.

All 1,306 protected core files remain unchanged within the 1,799 protected entries; preservation also covers the imported source and original inputs. No frozen v2.1 source or release was changed. Linux and Windows native builds completed; the headless server has zero Tauri/WebKit/GTK dependencies. The optional desktop requires its native GUI libraries. The GlassRoom server, broker, desktop and Research Pack binaries use the qualified Rust dev profile with desktop custom-protocol enabled; this seal makes no optimized-release performance claim. Their exact executable hashes and build profile are recorded in RELEASE_QUALIFICATION.json. The native custody engine and retained baseline keep their qualified input binaries.

## Packaging and OPSEC

Archive assembly reproduced byte-for-byte from pinned inputs; this is not a compiler reproducible-build claim. ABI/mode/inventory checks, full decoded archive-content scanning, private-state permissions and host postflight passed. Scanning includes the embedded Linux ZIP, binaries, pickles and nested data without executing pickle contents. Legacy UI HTML/scripts/templates and the retired launcher are absent. Four frozen tokenizer/model/evidence data files remain because the retained native core uses them; they provide no legacy web route.

Public-facing documentation, UI and top-level CLI use Supranon / GlassRoom. Internal compatibility symbols, historical sealed custody names and reviewed non-PII upstream constants remain unchanged. OPSEC_REVIEWED_UPSTREAM.json lists exact member hashes and reasons; it is not a blanket path exception. The public Kubernetes ClusterDNS template convention is documented by [Kubernetes](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/kubelet-integration/). No private keys or host credentials are distributed.

## Verification and scope

Release authority (raw Ed25519 public-key SHA-256): `465e04da52bde3ca4af40a97c527c519b44e5ba10d513e13b16f769f6ab443e3`.

From the unpacked ColdRoom package, run:

```text
python -I -B -S verify_release.py --dist <release-directory> --authority-sha256 465e04da52bde3ca4af40a97c527c519b44e5ba10d513e13b16f769f6ab443e3
```

The verifier uses Python's standard library and a trusted OpenSSL installation, imports zero runtime state and requires an independently trusted authority fingerprint. SIGNATURE_VERIFICATION.json outside the signed release directory records the final clean / single-bit tamper / restored exit sequence, extra-file control and final signature verification. Keeping that receipt outside the signed index avoids a self-referential digest.

ControlArena is deferred to a separate post-release addendum because its upstream MinIO client returns HTTP 410. It is not a release gate; no benchmark cluster or paid calls were launched here. Linux ARM64 remains deferred to suitable hardware. Dynamic SQL AST custody remains a follow-on adapter pack. Failed diagnostic attempts are retained as failures and are not counted as passing qualification.

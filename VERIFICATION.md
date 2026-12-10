# Template producer verification

This is the producer's verification map, not the recipient's accepted map in
[seed/VERIFICATION.md](seed/VERIFICATION.md).

| Obligation | Mechanism | Expected result |
| --- | --- | --- |
| Root hygiene | Producer workflow: committed documents and changed whitespace | Exit 0 on exact tested Git revision |
| Seed baseline | `python3 tests/neutral-template/test_baseline.py` | All regressions pass, including planted failures |
| Export and bootstrap | `python3 tests/neutral-template/test_seed.py` | Export equals committed seed; fresh recipient and docs change pass |
| Governance and architecture | Inspect accepted policy, architecture entrypoints and registered pages; use applicable qualified checks | Exact-revision evidence, authority and unresolved actions recorded; tool-specific requirements only when expressly accepted and applicable |
| Source and review authority | Foundation policy, accountable owner and effective GitHub controls | Actual accepted source and required check state |
| README acceptance | README Architect Gold profile | Verified assets, navigation, first success, rendering and editorial acceptance |

Use Git, Bash and Python 3 for producer-only tests from the repository root.
No downstream repository or product technology is required by neutral qualification.
Review source before executing tests. The seed's hygiene check does not
attest product correctness or policy authority.

## Independent admission

Qualify this repository and its reusable seed using local fixtures and actual
provider evidence. Do not require any downstream project's qualification,
release, migration, consent or availability. Establish an authorized, effective
replacement for the obsolete product-specific required status before admission;
verify applicable Foundation controls, source identity and repository-local
lock/authority reconciliation. No bypass is authorized.

See [qualification](docs/neutral-template-qualification.md) and
[transition holds](docs/neutral-root-transition.md). Historical source and
legacy obligations remain preserved in their original records; they do not
constitute a neutral Template qualification gate.

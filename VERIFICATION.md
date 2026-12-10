# Template producer verification

Status: proposed final-shape candidate; not admitted. This is the producer's
verification map, not the recipient's accepted map in
[seed/VERIFICATION.md](seed/VERIFICATION.md).

| Obligation | Mechanism | Expected result |
| --- | --- | --- |
| Root hygiene | Producer workflow: committed documents and changed whitespace | Exit 0 on exact tested Git revision |
| Seed baseline | `python3 tests/neutral-template/test_baseline.py` | All regressions pass, including planted failures |
| Export and bootstrap | `python3 tests/neutral-template/test_seed.py` | Export equals committed seed; fresh recipient and docs change pass |
| Governance and architecture | Qualified Qortara native checks per AGENTS.md | Repository-bound required evidence; unavailable is NOT_RUN |
| Source and review authority | Foundation policy, accountable owner and effective GitHub controls | Actual accepted source and required check state |
| README acceptance | README Architect Gold profile | Verified assets, navigation, first success, rendering and editorial acceptance |
| Legacy compatibility | Separate starter and existing native consumer qualification | Admitted source, historical pins, service continuity and rollback |

Use Git, Bash and Python 3 for producer-only tests from the repository root.
No Prism, LexLean or consumer runtime is required by neutral qualification.
Review source before executing tests. The seed's hygiene check does not
attest product correctness or policy authority.

## Required transition holds

The default branch requires the legacy Prism check. Do not replace or bypass
that check until accepted independent technical starter custody, release
containment, source-bound replacement qualification and effective provider
enforcement have been verified. This isolated candidate does not change rules.

Historical [technical verification](https://github.com/UOR-Foundation/template/blob/7bac617a78a1f8cf8a855409400baa0d76dd3f7d/VERIFICATION.md)
and original lock action remain preserved. No historical consumer pin or
acceptance obligation is changed. See [qualification](docs/neutral-template-qualification.md),
[legacy transfer](docs/legacy-starter-transfer.md) and
[transition holds](docs/neutral-root-transition.md).

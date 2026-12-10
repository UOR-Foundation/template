# Legacy Prism starter transfer checkpoint

**Historical consumer-custody record; no Template gate.** All downstream prerequisites
and retirement conditions recorded below are superseded as Template requirements.
They remain historical evidence and separate obligations of the consuming project.
No consumer qualification, approval, migration, release or availability gates Template
admission, merge, retirement of the legacy root check or release.

Historical status: quarantine projection verified; technical source and release admission
NOT_ESTABLISHED. This is a migration evidence record under
[#121](https://github.com/UOR-Foundation/template/issues/121), not a second
template contract, allow-list, release registry or consumer migration grant.

## Exact source correspondence

PrismPM main `25c5b38fbccf1d5461fd164ff6ce100b85f31d9d` carries index blob
`9621a53b002d92d151e334711cb15f477a8b4c23`, source
`a53f7fbf3caf550b03956a8794f2fcbdef21eae6` (#118, unmerged), index label
`blake3:557130ab6ff58fc4180f8fe0a61fac7448660f2c26983d9920739553b0660e2d`.
The actual Git tree of its object store contains 57 distinct objects, exactly
the index's 57 distinct labels; every one of 58 path-to-object blob identities
matches #118. No unreferenced object exists in that committed store. Only
46/58 match Template main; main also has two replaced paths absent from the
bundle. This is repository blob correspondence, not served npm tarball
verification, independent BLAKE3 recomputation or retroactive release approval.

PrismPM's `canonical-template.test.mjs` (blob f102bba8) and writer
`src/journey/template.mjs` (2c47400f) explicitly require
app/src/App.lex.tex, features/suites/app.feature and the named-app contract.
A blind source rollback to current main would violate that interface.

## Byte-preserving quarantine projections

Two actual Git tree objects were constructed from the existing source blobs
and independently read back through the GitHub tree API. They remove
root .github and ten producer governance/onboarding paths while preserving
every remaining path, file mode and blob identity. They are not branch or
release refs; unreferenced objects may be garbage-collected. The manifest
below plus the historical source commits can reconstruct them.

| Source | Projection tree | Files |
| --- | --- | ---: |
| `7bac617a78a1f8cf8a855409400baa0d76dd3f7d` | `918a7546d3fb1065098347665891f470b86d3321` | 48 |
| `a53f7fbf3caf550b03956a8794f2fcbdef21eae6` | `df831dfeafecd2197b881c4bbf721c4ef02e3614` | 48 |

Both projections deliberately retain locked instructions, technical claims,
model/scenario files and license notices exactly. Neither is a releasable
starter. In particular, AGENTS.md still contains the managed Qortara block
and README still describes inherited producer onboarding. Removing those
obligations or claiming their lock passes without an authorized technical
contract amendment is forbidden.

Excluded from the #118 projection (in addition to its root workflow):

- `.qortara/.gitignore` — `6477691aeab0a64e7fe0a52a8cbb503651f614c5`
- `.qortara/ledger.jsonl` — `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
- `.qortara/shadow.jsonl` — `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
- `ARCHITECTURE_INDEX.md` — `cc61ded1c18a2975e6c73378032474eb6f1372ae`
- `CLAUDE.md` — `605094e8646cd3e7c3fe1988672b810b25776ac3`
- `GOVERNANCE.md` — `37e50dde8fb5bc806b9c21e7569bd775b8cbc7b6`
- `SECURITY.md` — `e3ea34fe8de9c0c47751ff74af6b35b93fb47b16`
- `docs/README.md` — `3ff6cf7fd807a4a975dd30285c619ed381b1481f`
- `docs/qortara-template-pin.json` — `468a0f7e7b3fd1f2f9c460a71f5cc87e3e11cccd`
- `docs/qortara/governance-actions/external-instruction-lock-8931c560d6673f1b327e.json` — `69ae1b3c52d2d086380038650589fcf57b8677f3`

Retained #118 paths and their exact historical blobs:

| Path | Git blob |
| --- | --- |
| `.gitattributes` | `0247bb83669af3eecad3677c97abce0952e1a09a` |
| `.gitignore` | `7e865cc29b5219eb98445e759e21ed111c7e79c2` |
| `AGENTS.md` | `ad03351af0474bddb606ad56e97b9bc0f18b2238` |
| `CONFORMANCE.md` | `a7dd55737eca0433523da03d1aca452ecc4deed1` |
| `LICENSE` | `06daab1434a2b27becb232da5272efc4e93de299` |
| `LICENSE-APACHE` | `1b5ec8b78e237b5c3b3d812a7c0a6589d0f7161d` |
| `LICENSE-MIT` | `8f12286c285dec35ba0d324aff23cf46debe3987` |
| `README.md` | `2e44c4505259170366063406359e4dc7d764bf0f` |
| `TEMPLATE-CONTRACT.md` | `d8dea05c9f18705dd22a4c77f3a22e973b8eb9e4` |
| `TEMPLATE-VERIFICATION.md` | `bd16c04dc0052b6b85b4dbf0d912264ae89342b2` |
| `VERIFICATION.md` | `830b656da04a0dfc7163efbd7d6c428fd4986b1d` |
| `app/lake-manifest.json` | `fb9e49ac9070d8c1dfda3906538986260e47440b` |
| `app/lakefile.toml` | `8a515b9ff4c2e1b060ad6220992363425e51f824` |
| `app/language/prism.arch/entries/arch-component-kind.toml` | `dbd4780fd730208aef8e37d8085cb89a4fe03a86` |
| `app/language/prism.arch/entries/arch-component.toml` | `af43c9c8e28f20c9d00ca0c69448c39a0e7407a5` |
| `app/language/prism.arch/entries/arch-concern.toml` | `75fc2dfb50fc795b0a63b772d8e98905a822a96a` |
| `app/language/prism.arch/entries/arch-edge-kind.toml` | `ff413a4bcb2c3ff6d7bd54c6cfd9739a570f6252` |
| `app/language/prism.arch/entries/arch-edge.toml` | `64cf40e85e5ff5aef253d79bf9e0216136587606` |
| `app/language/prism.arch/entries/arch-model-kind.toml` | `0414bacc7c4927a00815933a216c3f444c9d9cb8` |
| `app/language/prism.arch/entries/arch-stakeholder.toml` | `c3ff77d92a25e11ca9aad4326fe6f20d1c8d4c54` |
| `app/language/prism.arch/entries/arch-standard-reference.toml` | `1eac4a3efa14810e0f74148cb729f22e74dc3cf0` |
| `app/language/prism.arch/entries/arch-text-application-model.toml` | `23ca3d904d7557f9076974190ce72c80b79d3a9c` |
| `app/language/prism.arch/entries/arch-view-class.toml` | `a49493d642a696ed6fbca9b7418500befcca7e14` |
| `app/language/prism.arch/entries/arch-view.toml` | `b75ebfa3acd6cc5b975bbda727db32c53785a747` |
| `app/language/prism.arch/entries/arch-viewpoint-class.toml` | `fb12ac479ebb2d15daa60d1aeebfe1a10b9016cc` |
| `app/language/prism.arch/entries/arch-viewpoint.toml` | `005fb8730c47248d21ab623e8211307908dea2d2` |
| `app/language/prism.arch/entries/holo-flat-validation-input.toml` | `9489644b73398c326d7be1f0d955c46677100a36` |
| `app/language/prism.arch/entries/holo-normalized-model.toml` | `919f2c8aa55dacde44861bf35b691f29b19a5670` |
| `app/language/prism.arch/entries/holo-standards-profile.toml` | `dfe904272b687b4a49cb4731f8151e52639a339b` |
| `app/language/prism.arch/entries/prism-bounded-byte-buffer.toml` | `745b919c7869c61729bd3604ee917443b676715a` |
| `app/language/prism.arch/entries/prism-browser-system-model.toml` | `8c88467aeba35af5f73fb54f2a50e69f6bcd8e61` |
| `app/language/prism.arch/entries/prism-production-system-model.toml` | `534ab287adecb2af7e9cbb740fe2ca334693acd5` |
| `app/language/prism.arch/entries/prism-unicode-text-codec.toml` | `ad3af5c179c87edc1f2d9d12336d65c7783f8fee` |
| `app/language/prism.arch/lexicon.toml` | `7639a320c7eb3d9ffd1d2ca4646e4bb8321d692e` |
| `app/lean-toolchain` | `0ec5999cc044e45c8e7c613fc6830e018b47d595` |
| `app/lexlean.lock` | `817793a98c86fda0133a0a34d1d81c5cbd78687d` |
| `app/lexlean.toml` | `2e0f48c195d61bf19ef24fdb3aecaf8ac56866b7` |
| `app/prismpm.toml` | `d28fed05716060a04104ca4100ba41cc02ae56ee` |
| `app/src/App.lex.tex` | `4e40e223a136e5d8ccc685b9b7edb2b022285720` |
| `app/src/Foundation/Bytes.lex.tex` | `f54f9c0266f082c693e9b3c7086e0bca8259a6e2` |
| `app/src/Foundation/View/Text/V1/Model.lex.tex` | `dcd17faef2d6f91476efa6538c426ffa9d879921` |
| `features/suites/README.md` | `71caf10363e25a4fc1ebeb07cc53453c6ba31969` |
| `features/suites/app.feature` | `515c8cc2d659ae06304e8364e8b1ef1f68a3aaea` |
| `model/authorities.toml` | `e7ed50012fd2c0bbd7ccf772508bb8c8668130a0` |
| `model/ids.toml` | `049dd51b9fa7b72db3add61bbe89e370f3c14dd9` |
| `model/ledger.toml` | `57e06831ed5e69e264e78e4e0d21c7343545cd8c` |
| `template-contract.json` | `30640cfae2fcb2ce2c4486ca0d960ccf963ed307` |
| `template.lock` | `046b452dc39b051285c877fd67caacc4c2e71d44` |

All retained files have mode 100644. This inventory is a one-time transfer
receipt, not a future runtime filter.

## Smallest proposed custody change

Preferred destination: an authoring subtree owned by PrismPM, proposed
`sdk/npm/prism-code/starter/`, outside its existing npm files allow-list.
Use the existing generated `templates/canonical/index.json` and object
store as the package format, not as the sole editable source. No additional
repository, registry, installer or packaging framework is required.

1. Accountable owner resolves #118 merits (APP-01 boundary, TC historical
   evidence, targeted R5 refusal qualification) and release containment.
   Choose an explicitly admitted source; neither quarantine projection
   establishes eligibility.
2. On an authorized PrismPM candidate branch, import the chosen immutable
   technical projection into the proposed authoring subtree with Git-native
   operations; compare every retained blob and notice to the selected source.
   Preserve original source commit/tree correspondence in review evidence.
3. Amend the technical contract's scope to Prism applications, not all UOR
   repositories. Reconcile AGENTS managed routing, README onboarding and
   license scope through the authorized technical release; verify any removed
   producer dependency and update the exact affected lock once. Do not
   rewrite historical consumer pins or conceal external-lock owner action.
   Preserve project-owned formal proofs and refusal obligations.
4. Adapt the existing packager to read only the chosen committed subtree with
   strict path/mode/label and destination preflight (checkpoint 04 candidate
   evidence). Bind the index's repository and source commit/tree truthfully.
   Preserve legacy readers; qualify any schema or source-identity change
   against actual consumers. Update package docs, skill source and generated
   copies, initializer help, DK-51 and related modeled obligations together.
   Use existing publish job with source admission, exact pack verification and
   served-byte readback. No latest or tag mutation as a side effect of transfer.
5. Before retiring the legacy root check, demonstrate exact package init,
   rename/restamp, check/build/verify, planted defects, nested destination,
   native platform behavior and release-source admission. Use the existing
   package qualification matrix rather than a new one. Only after owner
   acceptance and effective replacement gate should neutral Template main
   stop carrying technical product files.

## Consumer preservation and live service boundary

Read-only inspection, not exhaustive consumer census:

| Consumer at inspected revision | Source evidence | Transition disposition |
| --- | --- | --- |
| UORust ce49d41f | frame.lock (03032246) names immutable f6fd4613; bootstrap/frame-sync.mjs (3d91818d) has offline check, explicit commit pin, and Template-only lock generation | Preserve historical pins; qualify any future source change separately |
| UORust ce49d41f | bootstrap/render.mjs (f172c82c) and xtask/src/bootstrap.rs (66a3b223) bind Contract 1 repository identity and revision | Do not globally rename historical issuer; accepted versioned migration only |
| UORust ce49d41f | frame/frame.mjs (74ad3d67), FRAME_HOST points to https://uor-foundation.github.io/template/frame/ and fetches a content-addressed panels module | Live service dependency; endpoint availability, historical assets and replacement/rollback must be verified before retirement |
| LexLean 8d3ab0a5 | AGENTS.md declares historical creation at 0a1c7993 and retained claim discipline | Keep applicable local obligations; no forced repin |
| PrismPM 25c5b38 | IDE tools/prism-frame-pin.mjs pins b64cc73c; old Rust template.rs validates historical Contract 1 issuer; SDK README/skills/guide/test contain current Contract 2 source assumptions | Preserve old source identity; scope changes to new starter release and verify both contract generations |

The Template Pages settings endpoint was unavailable through this connector;
no claim is made about current Pages configuration or service health.
A full consumer inventory and native checks remain required. Do not close
#12, #104 or #118 merely because this projection exists.

No cross-repository write, settings edit, branch/tag creation for the
quarantine objects, publication, or protected merge occurred. A separate
technical owner decision and actual package tests are still required.

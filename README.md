# UOR Foundation Repository Template

![UOR Foundation Repository Template: technology-neutral repository governance](docs/assets/template-banner.svg)

[![Current main qualification](https://github.com/UOR-Foundation/template/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/UOR-Foundation/template/actions/workflows/check.yml)
[![Architecture and delivery](https://img.shields.io/badge/architecture-proposed-blue)](https://github.com/UOR-Foundation/template/issues/121)

Every Foundation project needs a reliable way to establish ownership, explain its
purpose, protect changes and demonstrate that its work is correct. Those
requirements should not force projects to use the same language or build system.

The proposed canonical template is a technology-neutral starting point for
repository governance, documentation, security and verification. Projects add
their own product code and relevant technical checks. This branch contains the
proposed neutral producer and seed; it is not an accepted or published successor.

## Contents

- [Start here](#start-here)
- [What the template provides](#what-the-template-provides)
- [Governance access](#governance-access)
- [Qualification](#qualification)
- [Repository layout](#repository-layout)
- [Existing Prism consumers](#existing-prism-consumers)
- [Contributing and security](#contributing-and-security)
- [License](#license)

## Start here

If you are evaluating the proposed neutral template, read the
[seed README](seed/README.md), then the [agent instructions](seed/AGENTS.md)
and [verification guidance](seed/VERIFICATION.md). You should be able to
identify who must establish local authority, which checks apply and what
evidence is needed without installing a Foundation consumer or Qortara.

This is a document-first evaluation path, not an assertion that a new neutral
repository can already be created from the GitHub **Use this template** button.
The current default branch still contains the legacy Prism contract and
application. Do not copy producer-specific records into a new repository or
adopt this candidate as an approved release.

### Try the neutral seed locally

From an inspected local checkout of the candidate revision, run the following
in a POSIX shell with Git and tar. Use only a verified seed tree; this is a
scratch evaluation, not a release installation or approval.

```bash
set -eu
revision=$(git --no-replace-objects rev-parse --verify 'HEAD^{commit}')
scratch=$(mktemp -d)
mkdir "$scratch/repository"
git --no-replace-objects archive --format=tar "$revision:seed" > "$scratch/seed.tar"
tar -xf "$scratch/seed.tar" -C "$scratch/repository"
git -C "$scratch/repository" init -q -b main
git -C "$scratch/repository" status --short
printf 'Scratch repository: %s\n' "$scratch/repository"
```

Success means the scratch repository contains the neutral documents and
workflow at its root, without copied producer ownership or journal history.
The files are uncommitted. Inspect the generated repository and follow its
README before establishing actual owner authority and provider checks.
Remove the scratch directory when finished. No consumer compiler, plugin,
MCP connection or Qortara runtime is required for this evaluation.

For maintainers evaluating distribution, see the [architecture proposal](docs/architecture/neutral-template.md)
and [qualification record](docs/neutral-template-qualification.md).

## What the template provides

| Common responsibility | Repository-specific decision |
| --- | --- |
| Governance and accountable ownership | Authorized maintainers, approval and exception rules |
| Clear documentation and architecture | Product purpose, interfaces and owned design |
| Security and contribution intake | Applicable reporting channel and response policy |
| CI assurance and traceable evidence | Relevant builds, tests, security checks and release gates |
| Agent guidance | Supported host and approved execution capabilities |

The [Foundation Governance Framework](https://github.com/UOR-Foundation/.github/blob/main/governance/GOVERNANCE.md)
and [Repository Standards](https://github.com/UOR-Foundation/.github/blob/main/STANDARDS.md)
remain authoritative. The template does not establish a second governance
framework or replace project-specific accepted obligations.

## Governance access

All contributors follow the same accepted repository policies.

- Portable: read the repository's instructions, governance, security,
  architecture and verification records; use authorized Git and CI.
- Native Qortara: use an authorized, qualified local runtime when available.
- Connected Qortara: consult the [canonical plugin repository](https://github.com/MythologIQ-Labs-LLC/qortara-logic-plugin)
  and [connection guide](https://github.com/MythologIQ-Labs-LLC/qortara-logic-plugin/blob/main/CONNECT.md)
  for the host-specific integration and verify actual capabilities.

None of these access routes grants approval or waives mandatory checks. An
unavailable required verifier blocks the affected operation.

## Qualification

The legacy main branch's check remains the existing Prism technical gate.
Its badge does not certify this candidate or Foundation-wide compliance.
The producer workflow tests root hygiene, the neutral baseline and committed
seed export. The seed workflow does not replace required product or governance checks.

Read the [qualification record](docs/neutral-template-qualification.md) for
current evidence and outstanding gates. The [active campaign](https://github.com/UOR-Foundation/template/issues/121)
tracks the transition, authority and delivery.

## Repository layout

| Location | Purpose |
| --- | --- |
| [seed/](seed/) | Proposed clean, technology-neutral repository content |
| [docs/architecture/](docs/architecture/) | Proposed architecture and dependency boundaries |
| [GOVERNANCE.md](GOVERNANCE.md) | Producer governance and accepted decision references |
| [SECURITY.md](SECURITY.md) | Producer security policy and unresolved local arrangements |
| [tests/neutral-template/](tests/neutral-template/) | Producer-only regression and bootstrap tests |
| [VERIFICATION.md](VERIFICATION.md) | Producer qualification map |
| [MAINTAINERS.md](MAINTAINERS.md) | Descriptive ownership and contribution evidence |

The producer retains its own records. Recipient governance must be established
for the recipient repository, not inferred from copied files.

## Existing Prism consumers

This final-shape candidate omits the old Contract 2 application and technical
contract from its root. Original bytes and history remain at their immutable
source revisions; the default branch is unchanged.
The [historical README at the exact baseline](https://github.com/UOR-Foundation/template/blob/7bac617a78a1f8cf8a855409400baa0d76dd3f7d/README.md)
preserves the original Prism application instructions, contract checker example,
command descriptions and technical layout. Refer also to
[legacy contract](https://github.com/UOR-Foundation/template/blob/7bac617a78a1f8cf8a855409400baa0d76dd3f7d/TEMPLATE-CONTRACT.md),
[legacy verification](https://github.com/UOR-Foundation/template/blob/7bac617a78a1f8cf8a855409400baa0d76dd3f7d/VERIFICATION.md) and
[transfer record](docs/legacy-starter-transfer.md).

No technical starter relocation, lock update, SDK repin or consumer migration
is authorized by this README. Do not merge this branch until the legacy
starter and effective replacement gate are accepted. The current release-source discrepancy is
tracked in [#118](https://github.com/UOR-Foundation/template/pull/118) and
[#121](https://github.com/UOR-Foundation/template/issues/121). Do not treat a
mutable latest-version command as evidence of an admitted release.

## Contributing and security

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
and the [repository instructions](AGENTS.md) before proposing changes.
Accepted legacy technical instructions remain in force for the existing
main and historical consumers. Proposed producer instructions here require
successor admission. Do not disclose vulnerability details
in public issues; see [SECURITY.md](SECURITY.md).

## License

The repository's existing [license](LICENSE) offers [MIT](LICENSE-MIT) or
[Apache-2.0](LICENSE-APACHE). Foundation-wide licensing policy and any
repository-specific exception are separate owner decisions. This candidate does
not amend existing grants.

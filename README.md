# UOR Foundation Repository Template

![UOR Foundation Prism of Refraction banner](docs/assets/prism-of-refraction.webp)

[![Neutral seed regression on main](https://github.com/UOR-Foundation/template/actions/workflows/neutral-template.yml/badge.svg?branch=main)](https://github.com/UOR-Foundation/template/actions/workflows/neutral-template.yml)
[![License: MIT or Apache-2.0](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue)](LICENSE)

**Start a Foundation repository without inheriting another project's code,
owner identities or evidence.**

New projects need clear ownership, useful documentation, security reporting
and trustworthy checks before they can collaborate safely. Rebuilding those
basics for every project wastes effort; copying another project's records can
also misrepresent who is responsible for the new repository.

The Template supplies technology-neutral starting files (the **seed**).
Choose your own language, build system and product checks. The template
repository (producer) keeps its own ownership and evidence outside the seed.

**Choose your first action:**

- Creating a repository? [Inspect and export the seed](#start-here).
- Maintaining the Template? [Review the qualification and repository layout](#qualification).
- Looking for the former product-specific starter? [Find its historical custody record](docs/legacy-starter-transfer.md).

The neutral implementation was merged in [PR #122](https://github.com/UOR-Foundation/template/pull/122).
It is not yet a versioned neutral release; see the [delivery record](https://github.com/UOR-Foundation/template/issues/121)
for accepted decisions and outstanding release obligations.

## Contents

- [Start here](#start-here)
- [What the template provides](#what-the-template-provides)
- [Governance access](#governance-access)
- [Qualification](#qualification)
- [Repository layout](#repository-layout)
- [Contributing and security](#contributing-and-security)
- [License](#license)

## Start here

To evaluate or adopt the neutral template, read the
[seed README](seed/README.md), then the [agent instructions](seed/AGENTS.md)
and [verification guidance](seed/VERIFICATION.md). You should be able to
identify who must establish local authority, which checks apply and what
evidence is needed without installing any consuming project or Qortara Logic,
an optional governance automation tool.

**Use the seed export below.** GitHub's **Use this template** button is enabled,
but currently copies the whole producer repository, including its ownership
and evidence records. It does not yet create a clean recipient root. Verify
the selected revision and its admission record before relying on it as an
approved release.

### Try the neutral seed locally

From an inspected local checkout of the selected revision, run the following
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

**Expected result:** the command prints the scratch path and Git lists the
uncommitted seed files (for example `?? README.md` and `?? .github/`).
Open that directory and confirm that `README.md`, `AGENTS.md`, `GOVERNANCE.md`,
`VERIFICATION.md` and `.github/workflows/repository-baseline.yml` are at its
root. There should be no producer `.qortara/` journal, producer tests or nested
`seed/` directory. This is a local starting point, not an authorized recipient.
Follow its README to establish actual owner authority and provider checks.
Remove the scratch directory when finished. No consumer compiler, plugin,
MCP connection or Qortara runtime is required for this evaluation.

For maintainers evaluating distribution, see the [architecture record](docs/architecture/neutral-template.md)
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

The producer workflow checks root hygiene, the neutral baseline and the
committed seed export. It exercises both valid and deliberately invalid
fixtures, plus a scratch repository initialized from the seed. Template
qualification and release are independent of every consuming repository.
The seed workflow does not replace a recipient's own required product or
governance checks.

The [qualification workflow](.github/workflows/neutral-template.yml) and
[verification map](VERIFICATION.md) explain what is checked. The badge reports
workflow status on `main`, not release approval or effective branch protection.
Verify the actual required check configuration and exact revision separately.

Read the [qualification record](docs/neutral-template-qualification.md) for
current evidence and outstanding gates. [#121](https://github.com/UOR-Foundation/template/issues/121),
closed on 2026-12-11, records the transition, authority and delivery.

## Repository layout

| Location | Purpose |
| --- | --- |
| [seed/](seed/) | Reusable technology-neutral repository content |
| [docs/architecture/](docs/architecture/) | Architecture and dependency boundaries |
| [GOVERNANCE.md](GOVERNANCE.md) | Producer governance and accepted decision references |
| [SECURITY.md](SECURITY.md) | Producer security policy and unresolved local arrangements |
| [tests/neutral-template/](tests/neutral-template/) | Producer-only regression and bootstrap tests |
| [VERIFICATION.md](VERIFICATION.md) | Producer qualification map |
| [MAINTAINERS.md](MAINTAINERS.md) | Descriptive ownership and contribution evidence |

The producer retains its own records. Recipient governance must be established
for the recipient repository, not inferred from copied files. Historical
repository documentation is preserved at its
[original revision](https://github.com/UOR-Foundation/template/blob/7bac617a78a1f8cf8a855409400baa0d76dd3f7d/README.md).

## Contributing and security

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
and the [repository instructions](AGENTS.md) before proposing changes.
Use the authenticated admission and owner records to determine operative
requirements. Do not
disclose vulnerability details in public issues; see [SECURITY.md](SECURITY.md).

## License

The repository's existing [license](LICENSE) offers [MIT](LICENSE-MIT) or
[Apache-2.0](LICENSE-APACHE). Foundation-wide licensing policy and any
repository-specific exception are separate owner decisions. The neutral transition does not amend existing grants.

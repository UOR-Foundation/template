# Technology-neutral template architecture

Status and authenticated admission decisions are tracked under [#121](https://github.com/UOR-Foundation/template/issues/121).

## Dependency invariant

Foundation policy defines obligations. The Template supplies reusable repository
conventions. Consuming repositories select their own product technologies and
qualification mechanisms. The Template must have no dependency on a downstream
repository's code, tooling, tests, packages, release, approval or availability.
Downstream migration and compatibility work are separate, consumer-owned
obligations and cannot block Template qualification or release.

## Distribution boundary

Keep producer records at the repository root and reusable defaults in
[seed/](../../seed/). Native repository creation is appropriate only when
the selected content is safe to copy. An approved committed seed subtree
can be exported with ordinary Git. No custom generator is required.
Recipient identity, ownership, security, applicable checks and evidence
are established at the actual recipient root. Never copy producer authority
or evidence as recipient facts.

## Governance access

Portable repository instructions and independent CI provide the common
access path. Authorized native Qortara and connected plugin/MCP capabilities
enhance governance; the proposed producer policy requires evidence outcomes,
not a particular runtime, except for expressly accepted applicable tool-specific
obligations. No route waives mandatory checks. See
[seed/AGENTS.md](../../seed/AGENTS.md). Do not introduce another bootstrap
cycle or infer authority from an available tool.

## Independent admission

Qualify the actual seed and producer root with generic fixtures, repository-local
governance evidence, authenticated provider controls, reader acceptance and
successor health. Replace obsolete product-specific provider requirements
through an authorized and verified transition, not a bypass. The actual
recipient's native product checks remain its responsibility. See
[transition record](../neutral-root-transition.md) and
[qualification record](../neutral-template-qualification.md).

Historical source, contracts and legacy incident receipts remain preserved.
They are not normative requirements for the neutral producer or seed.

# Technology-neutral template architecture

Status: PROPOSED. Candidate v1.3 under [#121](https://github.com/UOR-Foundation/template/issues/121).
The recorded Template accountable owner is @afflom; this page is not an approval.

## Dependency boundary

Foundation policy defines obligations. The neutral template provides reusable
repository conventions. PrismPM, LexLean, UORust and other repositories consume
those conventions. The base has no reverse dependency on a consumer's compiler,
runtime, package, proof or release.

## Distribution boundary

Keep producer records at the repository root and reusable defaults in
[seed/](../../seed/). Native GitHub template creation remains a preferred
distribution option only if the selected tree is safe to copy. A Git archive
of an approved commit's seed subtree is the dependency-free alternative.
No custom generator is proposed.

Never copy producer ownership, journal events, security contacts, approval,
lock owner actions or repository-specific architecture decisions into a
recipient. Establish these at the actual recipient root through authorized
onboarding; a clean seed is not initialized or compliant by itself.

## Governance access

Portable repository instructions and independent CI establish the common
access path. Qualified native Qortara and hosted plugin/MCP access enhance it.
They are not interchangeable evidence formats and no route waives an accepted
mandatory check. See [seed/AGENTS.md](../../seed/AGENTS.md).

## Technical contract transition

The existing Prism technical files, locked instructions, generated evidence
and qualification workflow remain intact on this branch. Transfer technical
starter custody only through an authorized, qualified and independently
versioned migration. Preserve grants, legacy pins, release provenance and
the current technical check until its accepted replacement is effective.
The [C1 containment issue](https://github.com/UOR-Foundation/template/pull/118)
is separate from neutral base acceptance.

## Admission

Qualify the seed locally and on the actual supported repository creation
path; establish owner acceptance, private reporting, tier-required controls,
trusted checks and exact revision evidence. Verify distinct consumer product
checks remain independent. No protected merge, release or downstream migration
is inferred from a candidate file or green local test.

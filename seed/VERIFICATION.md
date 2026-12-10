# Repository verification

This seed defines a common evidence procedure, not a universal test suite or
an accepted product-specific verification policy.

## Applicable checks

Establish the actual repository tier, accepted governance, product technology,
security risks and delivery targets. Map each applicable obligation to its
owner, command or provider check, expected result and required evidence.
Project-specific verification commands and release checks are NOT_ESTABLISHED
until the repository owner accepts them.

The candidate baseline workflow checks committed, nonblank UTF-8 seed documents
and Git's changed-whitespace diagnostics.
It does not certify ownership, Qortara compliance, product correctness,
security, release or native build coverage. Configure actual mandatory checks
and authenticated required status sources before protected admission.

## Change and evidence

Use exact base/head, actual changed content and dependencies to determine
relevant verification. Passive documentation may use lightweight checks
only when it cannot affect other obligations. Policy, workflow, executable,
generated, security, dependency or unknown changes require applicable broader
qualification or a hold. Mixed changes take the union of obligations.

Record commands, tool versions, exact revision, outcomes and meaningful
negative controls where applicable. Do not pass required work that failed,
did not run, was skipped unexpectedly, used stale or wrong-source evidence,
or was unavailable. A manual checklist does not replace a mandatory native
or hosted gate. Preserve independently required consumer tests.

## Admission

Apply the accepted review process and effective GitHub rules. Do not infer
approval from green CI, a file or an agent response. Record actual merge,
release and deployment separately from test completion.

## Evidence record

For each change use the repository's issue/PR evidence record. Identify the
repository, exact base and tested head (and merge-test revision if distinct),
scope, source of accepted requirements, applicable check/command and producer,
tool version when relevant, observed result and evidence location. State the
approval or exception receipt and affected blockers separately.

Use PASS, FAIL, NOT_RUN or NOT_APPLICABLE for individual checks. A required
check cannot be NOT_APPLICABLE without an accepted applicability basis.
Unknown policy or an inaccessible mandatory result does not authorize
admission. A local result is not a provider check; a supplied-data MCP result
is not native execution. Do not put secrets, private source or credentials
in a public receipt.

Provider configuration and trusted workflow ownership are separate from
hygiene. Require the actual accepted check source and review protection for
changes to the workflow and policy itself. The candidate workflow is not
self-authenticating and cannot establish those settings.

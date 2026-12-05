# Exact-source failure and result recovery

Use for the named failure under verified scope. Reuse saved execution/event
evidence first; make one bounded diagnosis, preserve the first failing phase and
later errors in timestamp order. No unscheduled status checks or unchanged retries.

## Identify the layer

Distinguish admission/permission, configuration, native clone/setup, inference,
result/schema, artifact storage, completion/capture and publication failures.
A metadata registration is not runtime eligibility or funded inference.
A healthy service/transport state is not a complete review.

- 401/403: locate the rejecting layer and exact credential consumer/account.
  Do not rotate or widen a token from a generic error.
- 404: verify current model/endpoint metadata and route before blaming credentials.
- 429: separate service budget rejection from provider rate limits using actual
  response evidence; retain Retry-After when available and stop unchanged retries.
- Invalid configuration: validate required supported fields before dispatch;
  increasing a deadline cannot repair a missing field or invalid enum.
- Timeout/silent stream: order actual command/gateway completions, deduplicate
  repeated records by identity and inspect capture/termination. A late capture
  failure may follow a completed useful result; do not rerun inference blindly.
- Storage/quota failure: identify the actual account/storage plane and supported
  quota/retention evidence. Preserve holds; deletion, quota changes, admin access
  or a new review need their own scope. No bypass or provider switch.
- Publication failure after a valid result: recover only that exact result through
  the supported idempotent native route, retaining unchanged acceptance checks.

Use the selected official supported CLI/API and approved profile; verify actual
capabilities/version when diagnosing incompatibility. No dirty upstream build,
site-packages hotfix, account substitution, auto model fallback or service patch.
Unknown context/output settings remain unknown; registered defaults do not prove
adapter forwarding or upstream limits. Technical changes need concrete evidence
and scope; do not invent spending ledgers, admission quotas or new approval caps.
Preserve signed limits and actual workload containment/deadlines.

## Complete input and authoritative result

Read the complete diff and focused context. If transport clips output, use a
trusted contiguous paged reader through EOF with every page bound to exact
head/base/full-diff digest/challenge. Page size is transport configuration,
not permission to omit source or a guessed source quota.

Validate the untouched authoritative artifact, not chat output, summary or a
clipped transcript. Require exact version/schema/key set, types/enums, referent,
complete findings, digest/challenge and supported completion proof. Preserve raw
data. Separate only documented controller-owned telemetry; do not broadly strip
unknown/duplicate fields, accept placeholder evidence or rewrite failure to pass.
A corrected parser/fixture needs focused offline tests before result recovery;
another paid review is not a parser test.

Reconstruct relevant complete calls by request/call identity rather than previews.
Check command safety independently: a substantive finding cannot approve a run
that left its authorised helper protocol. A complete isolated/manual review does
not fix automatic triggers or publish a missing native PR gate.

Trusted code owns cloning/preparation, binding, serialization, validation and
finalization; model prompts carry judgement and the exact supported schema.
Arm authenticated completion first and fetch the authoritative result after the
event; a notification is a wake signal, not the result or execution authority.
Verify startup once against real workload, reconcile uncertain launch before
replay and use only supported stop/recovery operations.

Correct the demonstrated failing phase before a covered retry; keep original
receipts and all substantive partial findings as unvalidated evidence. Support
reports should be minimal/synthetic/sanitised, with public/private separation
and actual publication coverage. Do not patch upstream, duplicate unchanged
reports, leak source/logs/keys or run paid diagnostic rehearsals.

---
name: review
description: Reviews exact PR candidates using the requested or configured route, honest coverage and complete evidence-bound findings.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Review

Use for an explicitly requested review or an actual required integration gate.
A review request is read-only: do not repair, post, merge, change configuration
or contact a service merely because this guidance describes those actions.

## Select the actual route once

Respect the named reviewer and project contract. If only review is requested,
use the configured route; ask only when selection changes an uncovered cost,
privacy boundary or acceptance requirement. Do not silently substitute providers,
models, tenants, self-hosted services or credentials after failure.

A required independent review is one review gate, not a second reviewer merely
because another skill uses the word independent. Preserve actually required
specialist/security/production review and CI. Choose risk-appropriate coverage:
mechanical prose/link edits need relevant inspection; behavioural changes need
affected tests and actual candidate review; trust/security/update/irreversible/
production changes need the required specialist and domain evidence.
Permission changes in prose and test deletion can be consequential.

## Apply explicit scoped exceptions honestly

When the principal explicitly selects a different project route, verify its
original live authority, exact subject/project/resource/activity, expiry,
revocation and restoration terms. Do not ask for a selection already covered,
contact the suspended reviewer or infer a fallback from service failure.

A guidance edit does not mutate signed conditions, automatic triggers or branch
protection. Resolve incompatible deployed controls only under specific coverage;
stop publication if the route cannot be enforced safely. Label local self-review
as self-review, never independent approval or a successful service review.
Expiry stops new exception-based work, not permission to renew or switch routes.
No new human-approval fallback or provider follows from a paused reviewer.

## Review complete, exact source

Bind repository/head/base/tree or full-diff identity, reviewer, focus, required
coverage and tests. Read the complete candidate and focused relevant context,
not clipped previews or a supplied summary alone. Where a native repository
clone is required, failed clone/authentication cannot be bypassed with a source
bundle. Keep reviewer execution read-only and credentials out of untrusted code.

Inspect actual findings across relevant review/issue comments and unresolved
threads. A status name, green colour or outdated thread is not candidate proof.
Verify service/organisation/publisher identity, authoritative completed result
and required genuine publication/readback. A similarly named hosted check is not
a specifically required self-hosted security review.

Retain every finding, including LOW, withdrawn claims, disposition and any
untested boundaries. Missing, malformed, incomplete, placeholder, failed,
skipped, replayed or stale results do not pass. Static skill scans, a healthy
service, a completed execution or self-review are not independent approval.

## Report and follow through within scope

Lead with actionable findings by severity/location, plain-language impact and
suggested fix; distinguish confirmed defects from hypotheses and gaps.
Use explicit severity labels so colour is never the sole signal. Escape
untrusted text and prevent mention notifications. Preserve complete findings,
not raw JSON/log dumps or silent truncation.

If implementation is separately authorised, verify/fix demonstrated issues, run
affected tests and push one coherent correction. The configured review/CI owns
the corrected-candidate rerun. No routine human handback for a covered repair;
escalate actual decisions/access/scope. Keep failed evidence and diagnose the
first failing phase before a corrected retry. Recover valid publication without
rerunning inference. No planted defects, empty commits or competing triggers.

For delivery, require exact current-head/current-base accepted review and
required CI through the actual protected merge route. A clean review grants no
merge authority. Review-only ends with findings, not source mutations or merges.
[Route and evidence details](reference.md) and [host setup](setup.md) describe
external contracts. No reviewer, scanner, publisher or fallback is bundled.

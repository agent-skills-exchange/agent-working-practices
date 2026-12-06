# On-demand integration review and merge-order proposal

Use for requested conformance and integration/dependency planning. Honor any
narrower project, component or PR scope. Produce a proposal: this guidance alone
authorises no lane code, comments, memory writes, merges, deployments, device
operations, new checkouts or cleanup.

## Establish contract and candidates

Read the relevant current integration contract and API/protocol schemas for the
named interfaces. Existing code or old memory is not an agreed contract; state
missing/disputed baselines. Make one bounded lookup of scoped project decisions
and open PRs, not unrelated diaries. Directory membership does not expand scope.
Record owners, exact heads/current bases, required gates and dependencies.

Use the project's actual contribution/review controls, not a universal reviewer
brand or human-approval convention. Inspect required CI and selected review
findings across relevant review comments, issue comments and unresolved threads.
An outdated thread may still represent an unfixed finding; verify the exact
candidate's correction. A “passed” summary, skipped job or empty single endpoint
is not proof of clean complete review. Verify source binding, publisher, coverage
and the project's actual blocking-finding policy.

## Check conformance and proof

Compare producer implementation, consumer use and agreed schemas/profiles for
each changed interface: routes, payloads and device protocols must match the
actual contract. Reuse passing tests only when source, interfaces and environment
still match. State test/hardware/role/authentication gaps honestly; a unit test or
code inspection alone is not an end-to-end result.

Review-only remains read-only. Running builds/tests or creating an isolated
integration worktree requires separately requested validation/implementation
scope and applicable live authority. Never edit lane code for a review, assume
a throwaway tree may be deleted, or treat a prerequisite as permission to install
dependencies or relax isolation. Use approved host routes when explicitly in
scope; otherwise report the missing proof.

## Propose the sequence

1. Show true producer/consumer and stacked-PR dependencies; distinguish blockers
   from related work. Order prerequisites first; expose cycles/incompatibilities.
2. Mark ready only when current required review/CI/conformance pass, unresolved
   blocking findings are absent and prerequisite integrations are complete.
   Readiness is distinct from authority to merge or deploy.
3. Name interfaces/gates to revalidate after each integration. A changed base
   can invalidate same-head proof; follow actual strict current-base/merge-queue
   rules. Reuse unchanged evidence, not stale approval or blanket reruns.
4. State the requested flow's end-to-end verdict or exact unproven segment and
   owner. Separate source, bench, staging, production and user acceptance.

Deliver a concise gate table, dependency order, blockers/owners and next actions
in the existing authorised response surface. Do not automatically create memory
records, post blocked-PR comments or send lane assignments. Persistent/external
publication needs actual write/send coverage. Follow the real host approval and
merge route: existing verified coverage need not be replaced by a routine question,
while absent authority cannot be supplied by a choice, this plan or a peer's
message. Start no automatic execution or monitoring.

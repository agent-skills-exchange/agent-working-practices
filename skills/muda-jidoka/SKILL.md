---
name: muda-jidoka
description: Diagnose abnormal waits, repeated launches or verification work that is delaying delivery.
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Muda and jidoka

Use for an observed delay or repeated work, not a routine process audit. Muda
concerns waste; jidoka concerns detecting an abnormal condition and stopping the
dependent work safely. The host's evidence, security and release policy governs.

## Find the actual failed phase

1. Name the slow step, expected duration and observed behaviour. A normally
   long build is not hung merely because its output is quiet.
2. Check the named host, path and earliest failed phase with bounded evidence.
   Distinguish contention, connection/setup failure, cold start and buffering.
3. Correct a demonstrated cause before another attempt. Reuse an existing warm
   API, readiness event or saved helper where suitable. Do not stack retries.
4. Preserve completed work and resume the unfinished phase. Reconcile uncertain
   side effects before replay. Stop only the unsafe/wrong work within authority;
   rollback needs a concrete reason and applicable permission.

For a regression, compare the last pass with the first failure, including process
and input-path changes. Use the optional poka-yoke regression-bisection procedure
to choose a controlled comparison, not another unchanged launch.

## Keep verification tied to delivery

Name the acceptance question each check answers. Use the smallest relevant
experiment; do not make unrelated historical reconstruction or new support
tooling a prerequisite for an authorised development test.

Batch related fixes and affected checks against one named candidate. Reuse
unchanged proof and run the required final integrated checks. Do not invent a
test suite merely because the real delivery boundary is harder to reach.

Move a coherent checked candidate into its authorised review/publication route.
Do not enlarge a ready slice or defer agreed requirements without the user's
direction. Preserve required security, authority, signing, review and CI gates.
Report implemented, reviewed, published and user-tested separately.

Read [selected cases](reference.md) only for the relevant host/tool or batching
problem. This skill does not start benchmarks, accounting, polling or monitoring.

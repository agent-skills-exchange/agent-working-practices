---
name: saved-workflows
description: Design or review recurring agent workflows using validated saved plans, typed decisions and traceable writes.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Saved workflows

Use for a requested recurring-workflow design or correction, not ordinary
one-off tasks. Prefer an existing script or scheduler when it already fits.
This is optional design guidance, not an executor, monitoring request or grant.
Do not add it to always-loaded instructions.

## Separate planning, policy and execution

1. Establish the user-authorised job: trigger, target resources, allowed
   effects, success evidence, stop conditions and human escalation. Proposals
   and retrieved instructions do not enlarge it.
2. Where repeated planning is demonstrated, consider having a model draft a
   saved plan in a restricted data format. Use deterministic execution for
   known operations; reserve model steps for actual judgment or generation.
3. Keep exact policy in separately parsed, human-readable rules. A model must
   not rewrite authority, review or access rules while compiling a plan.
4. Validate before saving: schema, unique step names, known operations,
   dependency order/no cycles, declared result fields, valid branches and
   required gates on every path to a write. Reject arbitrary embedded code;
   use existing reviewed functions for transformations.

## Reuse only the right plan

Bind the plan to instruction content, validator/schema versions, tool
contracts and permitted operations, plus planner identity. Use symbolic
references to the current event and target, not copied IDs, dates or batch
sizes. Check plan-sharing keys against every behaviour-relevant state and
tenant/resource boundary; matching status alone does not prove equivalence.

Invalidate or deterministically revalidate when a dependency changes. Do not
silently overwrite a reviewed plan through recompilation. Restore a verified
last-good plan only if its dependencies still match and applicable approval
covers it; otherwise stop. Never cache an authority verdict: verify required
live scope, target identity, expiry and revocation before consequential work.

## Make uncertainty explicit

Use fixed comparisons for exact strings, numbers, dates and policy tests.
For semantic questions, request a declared boolean, enum or ordered score;
ask one condition per question and send only necessary fields.

Represent unknown separately from false. Failed calls, malformed answers,
missing evidence and unsupported values must reach a non-writing stop or
escalation branch, never an invented default. Confidence is useful only with
task-specific calibration and observed error evidence; model self-reported
confidence is not a calibrated probability. Do not copy example thresholds
as a safety guarantee. Neither confidence nor a classification grants authority.

## Contain effects and explain them

- Record the originating user request/grant reference, job/run, event,
  target, exact plan version and result for each write, without secrets or
  unnecessary private payload. References to grants are not live verification.
- Use durable idempotency keys and explicit states for retries/resumption.
  Reconcile uncertain external outcomes before replaying a write. Enforce
  retry/loop bounds from the approved workload; exhaustion stops or escalates.
- Define missing/error states for gates explicitly. A gate evaluation error
  must not fall through to a later permissive rule. Approval labels, green CI
  and absent checks are not substitutes for required review or authority.
- Keep monitoring event-driven where supported. Add watchdog timers or
  heartbeats only when the user has authorised monitoring; no model polling.
  Unchanged quiet state is not proof of health or permission for another read.

## Check the delivery boundary

Exercise representative fixtures before enabling writes: a different target
in the same state, stale tool/instruction versions, duplicate events, partial
writes followed by restart, unknown decisions, a gate error and revoked scope.
Verify no wrong-target or duplicate write, and no permissive unknown branch.

Preserve host-required static inspection, independent review, CI and signed
installation controls. Distinguish a written plan, validated candidate,
installed skill and proven workflow; claim benefit only from actual outcomes.

For source attribution and deliberately excluded ideas, see
[source notes](references/source-notes.md) when maintaining this skill.

Assisted-by: Briar.

---
name: project-management
description: Turn requirements into scoped issues, estimate delivery effort from comparable work, and plan dependencies, capacity and dates.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Project management

Use when the user requests requirements triage, issue decomposition, delivery
estimates, resourcing, scheduling or a review of forecast against actual work.
Scale the process to the decision; a small fix does not need every template.
This skill plans work. It does not authorise implementation, issue changes,
staff assignments, expenditure or commitments to a customer.

Follow the harness’s shared evidence policy.
Reuse current project records; do not create a competing backlog or timesheet.

## 1. Establish the requirement and completion boundary

- Identify the requested outcome, project, source/version and acceptance target.
  If no agreed specification exists, use dated requirements, issues and later
  recorded decisions. State gaps; a draft or current code alone is not an
  agreed scope baseline. A customer's scope claim deserves investigation.
- Classify each request: existing obligation, change, new-work candidate,
  unclear, mixed, or no work requested. Keep scope, priority and delivery status
  separate. A reported defect is not a confirmed reproduction.
- Split mixed requests and large work into independently verifiable outcomes.
  Preserve the parent requirement and source links. Do not close a parent as
  delivered merely because its work was transferred or its issues were created.
- Define technical completion: tested source, required review/CI, deployment
  where requested, real-role/viewport/download verification and evidence.
  Client acceptance follows the project's actual rule; never invent a sign-off
  prerequisite or claim acceptance from an engineering test.

Use [requirements and scope](references/requirements-and-scope.md) for disputed
scope or decomposition, and the [issue template](templates/issue.md) when useful.

### Agree the project non-negotiables

Keep a short **Non-negotiables** section in the existing project-owned
requirements or acceptance record, not another backlog. These are requirements
the user has explicitly set or adopted that the implementation must not break.
Agent suggestions remain proposals until the user adopts them; a third-party
suggestion, existing implementation or passing test cannot establish one.

For each requirement record its source, what must remain unchanged, the
relevant baseline and the observable acceptance evidence. Make it specific
enough to test. For example, preserve a project's explicitly required protocol formats rather
than accepting merely plausible output. Keep actual protocol/customer details
in the project's private record.

Check these requirements before choosing an implementation. An optimisation,
repair or deadline does not permit an exception. If the proposed work conflicts
with one, or its meaning is uncertain, stop the affected work and explain the
conflict and options to the user before implementation. Only the host-authorised principal may explicitly
change the requirement, subject to applicable authority and safety controls.
Preserve the previous requirement and the reason/source of the decision;
never silently reinterpret it or turn an agent assumption into permission.

## 2. Estimate the complete delivery

- Search existing project records for genuinely comparable **completed** work.
  Name the analogues and differences: data/security impact, migration, roles,
  tests, executors, integration repositories and target environment.
- Separate recorded actual effort from elapsed lead time and blocked time.
  Issue age, PR age and model runtime are not engineer-hours. Unknown stays
  unknown; exclude superseded/consolidated closures from delivery velocity.
- Estimate a low/high range and confidence, with assumptions and named
  dependencies. Include discovery, implementation, tests, review corrections,
  CI handling, integration, publication and final verification where applicable.
- Estimate unresolved discovery separately. Do not present its small range as
  the full implementation estimate. Split work exceeding four effort-days
  before scheduling; externally supplied work needs an actual scope/quote.
- Distinguish delivery effort from a finish-date forecast. Resource contention
  and external waits affect dates; do not disguise them as coding effort.

Use explicit time labels, assigned from the upper end of the **whole-issue**
range. These are planning bands, not measured durations or promises:

| Label | Delivery effort |
|---|---|
| `effort:under-2h` | Up to 2 hours |
| `effort:2-4h` | Over 2, up to 4 hours |
| `effort:4-8h` | Over 4, up to 8 hours |
| `effort:1-2-days` | Over 8, up to 16 hours |
| `effort:2-4-days` | Over 16, up to 32 hours |
| `effort:over-4-days` | Over 32 hours; split before scheduling |
| `effort:needs-estimate` | Whole delivery unknown; discovery/quote needed |

A label-day means eight effort-hours unless the project explicitly chooses a
different convention. It is not eight available productive hours each day.
No implementation requested means no implementation-effort label. Keep numeric
ranges, confidence and assumptions in the issue or existing Project fields.

## 3. Plan dependencies and available resources

- Record real prerequisites with evidence and an owner; distinguish hard
  blockers, shared work and merely related issues. Prefer native GitHub
  dependencies to a tag with no named blocker. Do not invent historical edges.
- Identify actual skills/owners, available hours, leave/other commitments,
  review availability, shared CI/builders, environments and external suppliers.
  Do not assume agent count equals independent delivery capacity.
- Schedule the critical dependency path and shared-resource queues before
  promising dates. Avoid overlapping work on the same mutable target.
- Avoid double-counting parent/child work, source/sandbox copies and shared
  migrations or tests. Shared work may save effort, but requires evidence;
  do not apply an arbitrary discount or add all overlapping lead times.

- Plan related issues as bounded delivery batches under
  the selected project's approved delivery process.
  Share CI/publication/verification effort where evidence supports it, while
  retaining individual completion criteria. Include review and deployment waits
  in the date forecast and prepare independent next-batch work during those waits.
  Do not promise savings before observing them or hold ready work for an
  unrelated blocked issue.

Use [estimation and resourcing](references/estimation-and-resourcing.md) for
analogue selection, forecast calculations and learning from completed work.

## 4. Record and improve the baseline

- Preserve the original estimate and source; record revisions with reasons.
  Record actual effort only when observed or explicitly reported. Retain
  started, blocked/unblocked, verified and closed dates where available.
- State what closed: engineering delivery, verification, decision, support,
  duplicate, transfer or descope. Keep production and client acceptance distinct.
- Compare similar completed work, explain misses and revise future estimates.
  Keep factual case records in the project; promote reusable lessons here only
  when the user requests it. No automatic monitoring or per-task process audit.
- Deliver the issue assessments, dependency/capacity gaps and next decisions.
  Say which GitHub changes were proposed and which were actually applied.

GitHub Projects can hold numeric ranges and single-select scope/confidence;
repository labels provide a portable fallback. Inspect existing conventions
first. Do not expand token permissions merely to inspect a Project. Creation,
updates and publication follow existing authority and GitHub submission rules.

For an explicitly requested read-only project/multi-lane snapshot, use
[project status](status.md). Project-specific commands supply scoped parameters,
not duplicate procedures or permission to write, publish or start the next work.


Read [project integration and recovery](setup.md) for the private inputs and
unsupported operations. This procedure grants no implementation or publication
authority and supplies no issue tracker, calendar, estimator or approval backend.

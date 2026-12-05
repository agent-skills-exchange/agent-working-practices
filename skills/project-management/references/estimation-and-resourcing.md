# Estimate, schedule and learn

## Select honest comparables

Start with the existing issue history and completion receipts. Select work
with similar acceptance boundaries, integration targets and technical risk.
Explain material differences rather than estimating from title length or
lines changed. A one-line access/retention change can require more delivery
work than a large isolated presentation change.

For each analogue record source issue(s), delivered scope, measured quantity,
sample size and known gaps. Use comparable cohorts, not a median mixing
duplicates, decisions, new features and verification-only closures. Label
estimates based mainly on judgement accordingly; do not call them measured
or calibrated merely because an issue-age table exists.

Keep these quantities separate:

- **Actual effort:** recorded person-hours doing the work, including necessary
  investigation, tests and release work. Missing time records stay blank.
- **Elapsed lead time:** an identified start event to verified completion or
  closure, in a declared timezone. Creation may predate the real work start.
- **Blocked time:** recorded intervals and reasons; do not infer these from
  silence. Merge overlapping intervals before summing them.
- **Machine/service runtime:** CI, reviews and publication durations when
  actually recorded; parallel runtimes are not additive wall-clock time.

A dependency may span several issues. Track the feature once across its
repositories, and do not sum overlapping issue lifetimes as labour. Source
merge, sandbox publication and production release are different boundaries.

## Build a range

Include the necessary discovery, implementation, meaningful tests, independent
review/corrections, CI handling, integration, publication and final acceptance
checks. Avoid multiplying gates just because several guidance files mention
them. Keep genuine external waits separate from effort, and account for
shared CI capacity when forecasting elapsed delivery.

Record a low/high range, confidence, assumptions, exclusions and dependencies.
Use discovery-only estimates for unknown inputs, supplier faults or unclear
scope. An independent test commission cannot responsibly be estimated as
complete in the few hours required to send the brief.

Where useful, separate implementation and verification components, but retain
one total and do not count shared tasks twice. Identify risks that move the
range. Re-estimate when scope, target, dependency, reproduction or execution
conditions materially change; preserve the original estimate and reason.
Do not attach P50/P80 confidence claims without supporting distributions.

## Resourcing and finish dates

Before a dated forecast, identify the actual owner/required skills and
available capacity for the period. Account for other projects, support,
review work, leave and agreed working hours. Unknown availability is a
missing scheduling input, not implicit full-time capacity. Do not read
personal calendars or contact suppliers unless within the requested scope
and existing access/communication authority.

Sequence real dependencies, reserve access to contended builders/runners and
environments, then consider parallel work that can actually proceed safely.
Multiple agents do not multiply capacity when they share the same target,
reviewer or serial CI runner. Proposed owners are not confirmed assignments.

For a single unconstrained workstream, effort-hours divided by available
productive hours/day is a useful **illustrative** working-day range. For
example, 8–16 effort-hours at an explicitly assumed 4 available hours/day
implies 2–4 working days before additional waits. This is an example, not
measured project capacity. Real multi-owner schedules need dependency order
and resource availability, not just total-hours division. Account for
non-working dates when translating working days into calendar dates.

Do not add arbitrary contingency percentages, discount batches without
evidence or promise dates merely because tasks have time labels. Show the
critical path, remaining uncertainty and who must resolve it.

## Learn from delivery

Use the existing project record. The optional ledger header is a field guide,
not a new compulsory time-tracking system. At completion distinguish delivered,
verified, transferred, descoped, duplicate and decision-only closures.

Compare original estimate with recorded actual effort, and the date forecast
with observed elapsed time. Explain scope growth, missing dependencies,
review defects, repeated release cycles, external waits and shared-resource
queues separately. Never manufacture billable hours from activity timestamps.

Useful recurring corrections include defining data/role/retention rules
before release, identifying shared schema/types early, checking every required
role/viewport/control before the first closure candidate, and reviewing one
complete candidate instead of serial avoidable follow-on changes. Reuse
unchanged valid evidence while preserving required review, CI and live checks.

Keep case history in the project with source links. When the user asks to capture
a reusable lesson, update the appropriate procedure here without copying
sensitive project transcripts or treating past records as authority. Review
only at a requested/meaningful completion point; no new polling or compulsory
retrospective per small task.

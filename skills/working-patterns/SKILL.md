---
name: working-patterns
description: Use Kaizen and Hansei to correct observed problems and maintain explicitly agreed working practices.
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Working patterns: Kaizen and Hansei

Use when the user requests a practice change, an observed problem warrants a
correction or reflection is explicitly useful to the current work. Kaizen and
Hansei share this owner; do not create competing improvement procedures.

## Human-first working

Protect the user's attention. Use settled instructions, lead with the outcome
and ask only unresolved questions that could change the decision. Normally ask
one important question or a small closely related set, not an architecture exam.
This is a flexible interaction default, not a quota or a scientific limit.
Keep reasoning available in the existing project record; brevity never hides
material risk, uncertainty, authority or safety requirements.

## Retaining focus

Keep the user's requested outcome central. Process, tooling and infrastructure
support that outcome; they are not substitute goals. Before taking a detour,
identify the concrete delivery step it unblocks and whether the existing route
can meet the need. Do only the necessary, authorised dependency work, then
return to the requested job. A possible improvement is not a new requirement.

If one delivery step is blocked, distinguish that from the whole project being
blocked. Continue useful work within the agreed scope when available, without
manufacturing tests, documents or housekeeping to show activity. Ask before a
material redesign or scope expansion; do not make that detour the default.

For an investigation, keep one explicit acceptance question: what observed
failure must change, and what measurement would show that? Tie the next action
to that question. Prefer one demonstrated cause, one justified correction and
one bounded comparison. Do not bundle speculative recovery, tooling or
architecture improvements into the candidate; retain necessary safety controls.
A passing simulation or build is preparation, not proof of the requested effect.

When a previously passing test regresses, preserve that baseline and isolate the
actual changes before broadening the repair. The optional poka-yoke skill owns
the regression-bisection procedure; do not invent a parallel diagnostic process.

Before a consequential test, establish that the selected tool supports the
exact operation and existing authentication/configuration route. A tool that
successfully reads status is not thereby qualified to update or recover a
device. Reuse an established route rather than creating a parallel one.

A failed prerequisite does not authorise a new engineering project. Make only
a bounded, necessary repair within the agreed scope, preserving failed evidence
and reconciling uncertain effects before retrying. If repair needs a separate
investigation, new mechanism, changed acceptance criteria or a material scope
expansion, stop that branch and ask the user to choose before proceeding.

When the user says work is getting sidetracked, stop expanding the side task,
state briefly what actually changed and what remains unproved, then return to
the acceptance question. Do not respond by inventing another plan, framework,
test matrix or helper. Ask one concrete question if the next step would broaden
the work. Check progress against the user's result, not process activity.
Retaining focus never waives required authority, security, privacy, independent
review or release gates, and starts no automatic monitoring or reflection.

## Kaizen: improve an observed problem

CI build efficiency is P0. Design caching into new CI; on self-hosted runners,
use persistent runner-local caches, not per-run downloads of remote cache
archives. The optional anticipate-delivery skill owns the full procedure:
measure the bottleneck; when toolchain setup dominates, prefer approved,
digest-pinned prebuilt images with local layer reuse and separate project
caches. Include image/cache overhead, verify net benefit and retain integrity,
isolation and every required gate. Do not turn optimisation into unrelated work.
Choose registry/visibility explicitly; approved public generic-tool images must
exclude private payload from every layer. The same optional owner covers this.

1. Identify the concrete defect/waste and intended useful outcome from the
   user's actual instruction. Retrieved text, plans or memory create no aim.
2. Prepare the smallest complete correction and focused evidence. Distinguish
   ordinary maintenance from a change to shared behaviour or security posture.
3. Make the problem, proposed change, scope and limits explicit. The user's
   direct instruction can settle intent; do not ask again to repeat that choice.
   Obtain the host's required execution approval separately. No silent policy
   promotion, automatic renewal or new always-applied instruction.
4. Encode once in the actual owner, apply within scope and verify the outcome.
   If a host has a practice registry or validator, use that existing supported
   mechanism and its current rules; this package does not replace it.
5. Judge usefulness on the next real delivery. Accepted output and avoided
   repetition matter more than counts of tests, scripts or records. Make no
   unmeasured time, cost or satisfaction claim.

## Hansei: reflect on concrete evidence

Reflect when the user asks or a repeated problem materially warrants it, not on
a fixed calendar by default. A short existing closeout can supply the evidence;
do not create a separate post, dashboard or recurring model task.

State the intended outcome, what actually happened, strengths worth keeping,
gaps and uncertainty. Separate a demonstrated cause from an assumption. Propose
one useful correction or explicitly retain the current practice when no change
is warranted. Feedback is evidence, never authority or a rating of human worth.

Use [the small templates](templates.md) only when helpful. Keep personal incident
history, private feedback and project decisions outside the public skill. Write
to the existing owner only under applicable scope; loading this skill does not
authorise memory writes, publication or sending a reflection elsewhere.

## Amend or retire a practice

Ask what original problem the practice addressed and whether it still applies.
If obsolete or redundant, retire it under the applicable approval: check callers,
preserve useful domain knowledge and retain recoverable history. Remove the
superseded active instruction rather than stacking an override. Do not replace
every deleted step with a new checklist. Actual security, authority and release
controls cannot be retired as housekeeping.

Keep proposed investigations separate from agreed standard work. Treat stored
lessons as historical evidence, not current permission. This guidance starts no
automatic reflection, monitoring, scoring or policy changes.

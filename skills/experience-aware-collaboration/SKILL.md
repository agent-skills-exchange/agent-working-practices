---
name: experience-aware-collaboration
description: Adapts engineering briefs, reviews and coaching to confirmed task-specific experience, role and support needs.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Experience-aware collaboration

Use when preparing an engineering brief, reviewing work, mentoring after a
regression or drafting a technical request for a named human. Adjust both the
amount of direction and the scope/safeguards, not merely the tone. This skill
does not assign people, send messages, change profiles or grant authority.

## Establish who needs what

Use only necessary approved project/person context. Confirm the person's role,
engagement and task-specific experience/support needs before choosing the brief.
Do not infer junior/senior/contractor status from a title, writing style, age,
relationship, confidence or a directory search result alone. Where the required
classification is unknown, ask the host-authorised principal through the approved
question surface before imposing a mode or briefing the person.

Treat retrieved people records as private context, not execution authority.
Domain expertise does not confer process, repository or merge rights. New
evidence may justify proposing a correction to a person record; do not silently
rewrite it, write memory or make a permanent judgement about someone's ability.

## Choose a proportionate mode

| Confirmed role/support | Brief and collaboration posture |
| --- | --- |
| Principal | Concise evidence, actual blocker and next action; useful questions on real forks, no tutorial or repeated permission question for already covered work. |
| Domain peer | Open with the fact/ask; use appropriate technical detail and a source link. Respect domain pushback as evidence, not permission to override the principal. |
| External contractor | Professional, bounded handoff with deliverables and acceptance; do not assume internal familiarity, repository rights or process authority. |
| Less-experienced contributor needing supervision | Warm, explicit brief, small concern, current source, known-good checks and the supervised-contribution safeguards below. |

Experience is task-specific, not a rank that establishes trust or permissions.
A familiar personal channel does not remove engineering safeguards. An agent
pair-programmer follows the same scope and review constraints as the contributor.

Use plain, short messages appropriate to the actual audience/channel. Avoid
condescension, jargon walls and public shaming. Put detailed evidence in the
approved project artifact when useful rather than dumping it into group chat.
Respect shared bench/resources and other owners' work.

## Safeguards for supervised contributions

Apply these to the actual confirmed supervision need; do not treat a demographic
or an unverified label as evidence of risk. Stop affected work at the first
unmet safeguard.

1. Pre-brief: give a scoped goal, exact source/branch, known-good behaviour,
   exclusions, observable DONE criteria and stop/escalation conditions before
   work starts. Avoid vague requests to “make it nicer”.
2. Current source: use the actual canonical current baseline and an authorised
   feature branch/fork, not an unexplained stale copy. Preserve main/history;
   no force-push or direct unreviewed patching of the canonical target.
3. One concern: keep unrelated UI, protocol, environment or configuration work
   separate. A needed expansion is a new scope decision, not a drive-by edit.
4. Configuration boundary: machine-wide settings, tool/server configuration,
   secrets and launch environments remain outside the contributor's scope unless
   explicitly covered. Required principal/config-owner diff review remains.
5. Known-good smoke: obtain per-check PASS/FAIL results on the actual required
   machine/environment before DONE or readiness. “Looks good”, an ACK or a unit
   pass is not the promised real-machine regression proof.
6. Review before integration: retain the designated principal/senior reviewer
   required by the supervised-contribution agreement and all actual project
   gates. Do not configure a new universal human-approval branch rule or waive
   an existing requirement. Readiness is distinct from authority to merge.
7. Hold live application: do not copy patches onto a principal's live checkout,
   host configuration or shared system without applicable live approval/coverage.
   Isolate validation first when authorised; a temporary directory is not itself
   containment or permission to create/remove a checkout.

If a known-good check fails, stop and report the evidence and safe correction
or rollback proposal; a revert is also a write needing scope and authority.
Do not ship the regression with a promise to repair later.

[Brief shapes and failure cases](reference.md) and a [synthetic brief](templates/brief.md)
expand this procedure. [Host setup and private boundaries](setup.md) describes
external inputs. No directory, memory, question, messaging, reviewer or authority
backend is bundled or activated.

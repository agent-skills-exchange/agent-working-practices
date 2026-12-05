---
name: github-pr-submission
description: Prepares and delivers own-repository PRs through real review, CI, signed authority and protected integration.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# GitHub PR submission

Use for requested contribution preparation or own-repository development PR
delivery. Review-only stays read-only. This procedure grants no publication,
merge, deployment, account access, cleanup or upstream contribution authority.

## Establish scope and contribution rules

Read the target base's contribution instructions, PR template and applicable
project invariants before preparing the candidate. Verify exact repository,
ownership, branch/history policy and actual requested delivery boundary.
Do not invent signoffs, co-authors or a project's acceptance rules.

For an authorised own-repository delivery, prepare a coherent ready candidate,
not a draft used to suppress review. Use a draft only when explicitly requested
or required by the actual contribution contract; finish incomplete work locally.
For third-party upstream, prepare source/patch and a submission pack for the
principal; do not create upstream PRs or public comments as an agent under this
procedure. A repository reference is not publication permission.

Preserve unrelated dirty work, private settings and concurrent changes. Keep
source aligned with current base before review where the project's gates
require it; never rewrite published/shared history merely for convenience.
Use the host-approved Git route, signing and credential selection. Credentials
and software signatures are not action approval. Unexpected authentication
prompts stop writes; do not bypass the route or alter security settings.

## Prepare and verify the whole candidate

Keep one clear outcome with complete dependencies and contribution-template
fields. Disclose assistance truthfully using the target's required convention;
use Assisted-by for AI help rather than invented AI co-authorship or human DCO
signoffs. Preserve factual/signed history and required notices.

Check the project's user-established non-negotiables against the change and
its acceptance evidence. Do not remove tests, change expected results or weaken
a requirement to make the candidate pass. Stop affected work and obtain the
actual authorised change decision if a requirement conflicts.

Use focused regression checks while editing and mandatory integrated checks
on the coherent candidate. Review depth follows actual risk and project rules;
do not add a paid review to every mechanical edit or multiply the same gate.
Run eligible CI and required review together with one trigger owner.
Preserve separately required specialist/production checks.

## Resolve findings and integrate

Read every finding, verify against exact source, repair demonstrated defects
within implementation scope, test and push a coherent correction. Let configured
review/CI run on the new head. Preserve LOW findings and failure dispositions.
No empty commits, draft toggles, planted bugs or unchanged service retries.

Require genuine accepted review and publication, required CI, exact head/current
base, complete coverage and no unresolved blocking findings. A scoped explicit
review exception applies only within verified coverage; self-review is labelled
honestly, never represented as independent approval or a service pass.
Do not substitute providers or require new human approvals from generic wording.

For admitted ordinary delivery with live merge coverage, complete the protected
merge route rather than stop at a green PR. Verify actual protections and native
auto-merge support; required checks must bind current base or an equivalent queue.
In a squash-policy repository, the native operation can be
`gh pr merge --auto --squash --match-head-commit HEAD PR`.
Follow actual history policy elsewhere. Never use an admin bypass or weaken gates.

Verify actual merged state/commit and the requested deployment/acceptance boundary
before closing work. Source merged is not deployed, hardware-tested or accepted.
Keep one short owning record, not another queue or ledger. No model polling,
unsolicited watchers or duplicate review triggers.

[Delivery and recovery details](reference.md) covers changed bases, deployment
and exact-scope cleanup. [Host setup](setup.md) describes external interfaces.
No GitHub client, reviewer, CI runner, credential or merge service is bundled.

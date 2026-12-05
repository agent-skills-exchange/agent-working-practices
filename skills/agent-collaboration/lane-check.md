# Anything else for this lane?

Use for an explicitly requested read-only check of whether this agent has work
left before the user switches attention. Report only: do not edit files, commit,
push, comment, send messages, write memory, claim work, start workers or clean up.

## Gather once, within this lane

- Establish stable project/lane identity, checkout and owns/never boundaries
  from existing records; never use folder basename as identity. Compare the
  directory's canonical path with live evidence where available; flag path drift.
- Read relevant inbound requests and claimed-but-unfinished items from the
  configured project record. Match by durable work-item ID: an old open result
  superseded by verified DONE is stale, not actionable. A progress/ACK entry is
  not itself a request or proof of completion.
- Distinguish outgoing requests waiting on peers from this lane's work. Inspect
  only this checkout's relevant VCS state through the approved host route.
  Attribute dirty work before calling it owned or ready to ship; preserve others'
  changes. Untracked scratch alone is not an obligation to clean it.
- Include relevant document-review inboxes or owned issues/PRs only within the
  requested scope. Do not inspect peers' dirty trees or widen scope because a
  resource appears in a directory or memory result.

Follow the host evidence policy: one bounded observation, not ticket polling or
a full project audit. Missing tools, inaccessible inboxes and unknown ownership
are coverage gaps, not evidence that nothing remains.

## Lead with the verdict

| Verdict | Evidence needed |
| --- | --- |
| WORK | Confirmed unfinished request or owned work in this lane, not superseded by completion. |
| WAITING | No confirmed actionable work here; a named peer, decision, resource or gate blocks progress. |
| UP TO DATE | Requested relevant sources checked; no actionable inbound/owned work or known wait remains. |

If evidence cannot support a verdict, say UNKNOWN and name missing coverage;
do not claim UP TO DATE. Qualify any narrower confirmed finding. Neither WORK
nor a ticket grants execution authority.

Give one short summary and only necessary lane/project/path, actionable work,
waiting owner/item, VCS ownership/state and optional items. Separate optional
nice-to-haves from obligations. Take no next action. Use a small useful question
through the host-approved surface only when a real decision is needed, not as a
routine step for WAITING/UP TO DATE. Separately requested follow-on work still
needs applicable scope and live authority. Create no memory or external post.

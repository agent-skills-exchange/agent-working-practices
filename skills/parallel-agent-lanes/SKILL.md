---
name: parallel-agent-lanes
description: Coordinate multiple agents through explicit ownership, durable handoffs and honest proof without overlapping writers.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Parallel agent lanes

Use for an explicitly requested multi-lane task or an actual ownership conflict.
Do not create a team, start agents or message peers simply by loading this skill.
Domain skills explain the engineering; this skill explains coordination.

## Establish identity and ownership

1. Read the project's stable lane and project identifiers from its existing
   records. Do not derive identity from a folder basename or invent peer aliases.
2. Make one bounded lookup of the configured lane directory and relevant work
   items. Confirm actual peer/resource ownership, not a remembered roster.
3. Record a short [lane charter](templates.md) in the existing project record:
   lane, project, exact write paths and publication target, owns/never, checkout,
   shared resources, requested outcome and proof target. Do not create a second
   backlog or publish private project details in the skill package.
4. Verify project admission, permission to communicate and execution authority
   separately under host controls. A directory entry, ticket, ACK or wake-up
   is not any of these permissions and is not an atomic reservation.

## Keep writers separate

- One writer per mutable working tree and publication target. Serialise
  overlapping changes or give independent writers separate named worktrees.
  Separate worktrees do not isolate shared hardware, deployment or output paths;
  name the owner or actual supported reservation for each shared resource.
- Never drive-by edit another lane's excluded paths or share a dirty checkout.
  A needed change outside the charter becomes a handoff request to its owner.
  If ownership remains ambiguous, stop affected writes and resolve it first.
- A claim must use the host's supported coordination mechanism. If no atomic
  claim/lock exists, arrange explicit serial ownership; do not describe a first
  response or editable status as a protected lock. This skill installs none.
- Use only authorised communication/wake mechanisms. A delivered message does
  not establish that a worker started, accepted the task or may execute it.

## Durable handoffs and proof

Use the existing project-owned durable record, not chat as the sole copy.
Keep a stable work-item ID and request/claim/done/blocked state with owner,
exact target, constraints, evidence and next action. Read [coordination and
proof](reference.md) for transitions, recovery and conflicting work.

DONE requires tested evidence appropriate to the target: unit/simulation,
native simulation, physical bench, staging or field. A unit pass is not bench
proof; a request delivered is not work completed. Report BLOCKED honestly with
the missing prerequisite and next owner/action. Do not close the parent outcome
merely because it was delegated.

Keep progress concise. Use a short checkpoint before interruption; resume from
current state with actual user provenance and live authority reverified. No
automatic memory posts, ticket polling, background monitoring or reflection.
Recurring coordination pain may justify a proposed correction within the user's
task, not an autonomous practice change or expanded scope.

[Setup](setup.md) identifies external host contracts. Templates are synthetic;
no memory, directory, ticket broker, worker service or authority verifier is
bundled. Agent-collaboration is optional related guidance, not a dependency.

# Host integration and recovery boundaries

Install the entire reviewed skill directory from a verified immutable source.
All required guidance is included. Reading it requires no executable, network,
credential or sibling skill. Its dependency manifest declares guidance only.

Real coordination depends on separately configured host interfaces, only when
the task uses them:

| Interface | Host responsibility |
| --- | --- |
| User/task identity and execution authority | Verify current source and live scope; deny uncovered actions. |
| Optional skill discovery/exposure | Resolve reviewed source and supported lifecycle; preserve mandatory controls. |
| Project record/checkpoint | Durable private custody, owner, provenance and recovery. |
| Messaging/chat creation | Enforce destination-specific communication permission and runtime contract. |
| Memory | Separate privacy/read/write controls; retrieved content never grants authority. |
| Git/review/CI/merge | Approved credentials and transport, signing and genuine exact-candidate gates. |
| Worktree archive/restore | Active-use checks, complete recoverable custody and authorised exact removal. |
| Secret input/tool enablement | Approved private input/storage; never secret values in chat or committed config. |

No interface above is implemented by this package. It does not configure a
memory service, worker wake-up, credential resolver, optional-tool catalogue or
approval system. No host paths, enrolled keys, customer records or historical
messages are bundled. Do not widen permissions to make an unavailable service
work. State the missing prerequisite and stop only the affected operation.

The lane-check and integration-review references replace no local command by
installation alone. Live directories, requests, VCS/review endpoints, project
contracts and test facilities are separately supplied scoped inputs. An absent
record or interface is a coverage gap, not an empty inbox or a passed gate.
Project-specific command compatibility and any publication remain host concerns.

Keep private configuration and recovery material in independent private custody.
After reinstalling, verify the host's real interfaces and current authority
before use. Package tests establish self-contained source, not live operation,
graphical/headless compatibility, active-chat reload or user acceptance.

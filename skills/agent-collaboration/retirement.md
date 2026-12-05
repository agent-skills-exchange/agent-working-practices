# Safe worktree retirement

Cleanup is an action with its own scope, not an automatic consequence of reading
this skill. Use the host's supported lifecycle tool and live authorisation.
Do not remove the primary checkout, a peer's tree or an active task's resources.

Before retiring an exact named checkout:

1. Establish its owner and check active task/tool use. A finished PR does not
   prove the worktree is unused. Protect shared, pinned or otherwise retained
   trees according to the host's rules.
2. Inspect relevant staged/unstaged changes, untracked and ignored assets,
   unpushed commits and embedded repositories/submodules. Do not discard other
   owners' work or assume a snapshot includes ignored files and nested repos.
3. Agree the disposition of unpublished work within existing scope: publish,
   preserve in verified recovery custody, or explicitly authorised discard.
   Secrets and private configuration stay private; do not commit them to make
   a backup convenient.
4. Verify a recoverable copy of all material work, including any separately
   preserved assets. A commit existing only in the checkout to be removed is
   not remote recovery. Check the actual restore mechanism and evidence.
5. Recheck exact target and live cleanup coverage, then use the recoverable
   archive/retirement route where supported. Never use broad recursive targets
   or destructive Git reset/checkout to make the tree appear clean.
6. Report the exact retained/retired path, recovery pointer and any unresolved
   blocker. Do not call a backup with the original tree retained completed
   cleanup, or claim deletion when only retirement was proposed.

An unavailable archive service or recovery gap means stop before removal and
report it. This package supplies no archive tool or automatic cleanup hook.

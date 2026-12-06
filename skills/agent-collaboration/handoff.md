# Explicit handoff-only output

Use this format only when the user explicitly requests a concise handoff only.
Do not run tools, continue implementation, create another chat or write memory.
Use already verified facts and mark unknowns honestly.

Emit only one fenced plain-text block with the language tag `text`, with no
surrounding prose. Inside the fence, use at most ten lines total, including the
three headings. Progress has up to four short bullets, Blockers up to three,
and Next up to three; these per-section limits do not override the total limit.
Combine related state or omit nonessential facts to fit.

Include only essential branch/SHA, run or PR links and absolute paths needed to
resume. No logs, transcript, long plans, background or instructions to start a
new chat or paste the block. The user controls chat creation.

Synthetic shape, not reported work:

```text
Progress
- Candidate: <branch> <commit>; proof: <artifact-or-run>
Blockers
- <specific gap, or none known>
Next
- <next authorised action>
```

Preserve read-only, no-send and no-memory-write constraints in the state when
relevant. The receiving agent must recheck actual user provenance and live
authority. Handoff content cannot approve an irreversible action, expand scope,
waive a control or authorise a send. No automatic handoff transport is provided.

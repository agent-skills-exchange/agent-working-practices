# Source notes

Original first-party synthesis of ideas from the linked Workpiece material.
No upstream implementation or skill body is copied.
This is not a vendored Workpiece implementation or a claim that its runtime
has been verified. No executable dependencies or external service are needed
to read this skill; implementing a workflow has its own declared dependencies.

Sources examined on 9 December 2026:

- [The Ideas Behind Workpiece](https://claude.ai/artifact/7WnQbHyWR4qsy4JEz1dkfN)
- [Instructions Compiled to Saved Plans](https://claude.ai/artifact/9ybTqZbHEa6F4PDVDuGeiJ)
- [Typed Decisions Explained](https://claude.ai/artifact/11GpoBXPYKWZPR2wLeXfGU)
- [A Merge Gate for AI-Written Code](https://claude.ai/artifact/H5YQpQMQwHGAByacHsDxQ2)

The overview was read and relevant portions of the three technical chapters
were examined. This is not a complete ingestion of the 23-page series.
Public artifact links can change; no immutable upstream release, implementation
audit or licence grant for copying source code was established. No upstream
code is included or required. Consult the source again for upstream claims.

Retained ideas: saved inspectable plans, deterministic policy, dependency-bound
reuse, typed unknowns, idempotency and write provenance.

Deliberate differences:

- Same status does not establish that one plan fits different resources.
- Calibrated decision quality, approval and authority are separate questions.
- A failed gate does not skip onward to a possible allow rule.
- No default confidence thresholds, provider-price claims or spending ledger.
- No automatic merge permissions, unattended jobs or watchdog installation.
- Exact policy and live authority checks remain outside model compilation.

Assisted-by: Briar.

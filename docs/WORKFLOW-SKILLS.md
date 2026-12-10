# Choose the workflow skill that fits the task

These are separate optional skills, not new Briar core dependencies. Start with
one; no service, catalogue-wide load or automatic installation is required.

| Your task | Select | What is supplied |
| --- | --- | --- |
| Design or correct a recurring workflow | [saved-workflows](../skills/saved-workflows/SKILL.md) | Guidance for validated saved plans, dependency-bound reuse, typed unknowns, idempotency and traceable writes. No scheduler or executor. |
| Run a fixed read-only sequence whose targets/actions are already decided | [guarded-tool-workflows](../skills/guarded-tool-workflows/SKILL.md) | Receipt-guarded inspection/comparison of one regular-file pair. Optional Linux/procfs/Python 3.11+ helper; no arbitrary commands or writes. |

For a one-off independent read, use the normal host tool. Neither skill starts
monitoring, learns workflows, caches authority or installs upstream Workpiece or
HarnessMinusMinus. Source inspiration and limits are inside each skill.

## Use one without the rest of the harness

1. Select an accepted full commit of this canonical repository. Inspect the
   entire selected skill directory, its manifest and required local files.
2. Complete your host's provenance, static intake, review and permission checks.
   An unavailable required check stops activation; a package digest is not a grant.
3. Install only that complete directory using the host's supported mechanism.
   Record the full commit, selected subpath and package digest. Preserve private
   host rules and old recovery material when replacing an existing installation.
4. Invoke only for the chosen task. For the comparison feature, first read its
   setup requirements and run its bundled synthetic tests. File equality does
   not authorise a later action or lock the file against later modification.

## Improve the canonical source

Check for an approved newer canonical revision at the start of maintenance or an
explicit update request, not by polling or silently following a branch tip.
Inspect the diff and rerun affected tests/static intake before changing a pin.
Propose generic changes through this repository's normal PR process under
[CONTRIBUTING.md](../CONTRIBUTING.md), not a maintained local fork. Keep site
configuration private. Preserve GPL-3.0-or-later and third-party rights.

Passing local tests is not publication, host installation or active-chat adoption.
No cross-host integration or measured token/cost benefit is claimed here.

Assisted-by: Briar.

# Agent working practices

Twenty-one optional [Agent Skills](https://agentskills.io/specification) for planning,
evidence, improvement, feedback and considerate shared work. This is development
source, not an installed policy pack.

Canonical source: [agent-skills-exchange/agent-working-practices](https://github.com/agent-skills-exchange/agent-working-practices).

| Skill | Use when |
| --- | --- |
| [Toyota Way Practices](skills/toyota-way-practices/SKILL.md) | Select the relevant practice without loading the whole collection. |
| [saved-workflows](skills/saved-workflows/SKILL.md) | Design or review a recurring job's saved plan, typed unknowns, idempotency and write gates; guidance only, not a scheduler. |
| [guarded-tool-workflows](skills/guarded-tool-workflows/SKILL.md) | Run an already-decided read-only file-pair inspection/comparison with explicit receipt guards; optional Linux/Python helper. |
| [working-patterns](skills/working-patterns/SKILL.md) | Apply Kaizen/Hansei to an observed problem or requested reflection. |
| [respect-for-people](skills/respect-for-people/SKILL.md) | Protect attention, dignity and existing work. |
| [kyosei](skills/kyosei/SKILL.md) | Coordinate shared resources without disrupting others. |
| [karma-feedback](skills/karma-feedback/SKILL.md) | Preserve explicit positive/negative user feedback without scoring people. |
| [shoshin-known-unknowns](skills/shoshin-known-unknowns/SKILL.md) | Missing evidence affects a decision. |
| [muda-jidoka](skills/muda-jidoka/SKILL.md) | An observed delay or repeated work obstructs delivery. |
| [poka-yoke](skills/poka-yoke/SKILL.md) | Similar symptoms or false-ready signals cause wrong next steps. |
| [anticipate-delivery](skills/anticipate-delivery/SKILL.md) | Preparing complete project scope and delivery prerequisites. |
| [action-risk-colour](skills/action-risk-colour/SKILL.md) | Explaining the type and severity of a consequential action. |
| [project-management](skills/project-management/SKILL.md) | Requirements, scope, non-negotiables, honest effort/dependency/capacity planning and read-only project status. |
| [ask-multiple-choice](skills/ask-multiple-choice/SKILL.md) | Small useful questions through the host-approved surface; no invented answers or approval substitution. |
| [agent-collaboration](skills/agent-collaboration/SKILL.md) | Optional discovery, ownership, recovery/handoff, read-only lane checks and integration planning. |
| [parallel-agent-lanes](skills/parallel-agent-lanes/SKILL.md) | Multiple agents with explicit write boundaries, durable work items and target-specific proof. |
| [skill-authoring](skills/skill-authoring/SKILL.md) | Create or simplify focused skills with complete dependencies, useful behaviour and required validation preserved. |
| [experience-aware-collaboration](skills/experience-aware-collaboration/SKILL.md) | Adapt briefs/coaching to confirmed support needs, preserve supervised-contribution safeguards and keep people records private. |
| [github-pr-submission](skills/github-pr-submission/SKILL.md) | Complete own-repository delivery through contribution rules, actual review/CI and authorised protected integration. |
| [review](skills/review/SKILL.md) | Exact-candidate review, configured route identity, honest exceptions and complete findings. |
| [preloop](skills/preloop/SKILL.md) | Requested native App review, source/result/publication bindings and supported failure recovery. |

One repository is the canonical source for this collection. Each skill has its
own directory and local references; it can be installed separately. Reading one
does not require loading its siblings. None grants authority, configures tools,
changes host policy or starts background work. Host security, privacy, approval,
review and release controls continue to govern execution.

## Install a reviewed revision

Select an accepted **full commit ID**, verify the source and package integrity,
then install the required `skills/<name>` directory **with all its contents**
using your host's supported skill installer or alias mechanism. Do not follow a
moving branch automatically. Record repository URL, full commit, selected path
and package digest in the host's install record. A local checkout/cache is an
installation, not another maintained implementation.

Do not install this candidate over an existing skill of the same name. Validate
the replacement, update callers and aliases in one controlled cutover, and
retire the previous maintained implementation. Preserve private recovery/history
and site policy separately. No automatic installer or privileged integration is
provided here.

## Dependencies and recovery

All twenty-one guidance features have no required external skill or executable
dependencies. Their Markdown reference files are included. Related skills are
optional navigation, not prerequisites. Karma feedback additionally includes an
optional Linux/Python ledger helper, its tests and private-recovery instructions.
Guarded tool workflows separately includes an optional Linux/Python regular-file
comparison helper and its standalone tests; it is not an arbitrary tool executor.
Saved workflows contains design guidance, not a workflow engine. See
[choosing between them](docs/WORKFLOW-SKILLS.md) before selecting either.
No live feedback data is included or accessed by package tests. There are no
runtime scripts to fetch from an author's laptop. Each skill's `dependencies.json` uses the existing
Agent Skills Exchange dependency profile; its metadata points to that manifest.
The root `dependencies.json` indexes the twenty-one declarations and records validation
tooling. It is not a second installer or resolver.

Repository validation uses Linux, Python 3.11 or newer and its standard library
(including the bundled ledger tests). Guidance remains usable on other hosts;
the ledger helper does not claim Windows support:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

These commands do not call a model, access the network, inspect accounts or
modify installed skills. They check packaging/link and regression invariants;
they do not prove host enforcement or safe real-world operations.
See [development review and known limits](docs/REVIEW.md) for static-scan triage
and the distinction between source publication, private recovery and live cutover.

All required first-party guidance, scripts, schemas, templates and assets for a
released package must be committed and pushed. If new dependencies are added,
declare their complete closure, exact reviewed upstream commit/subpath, content
digest, licence and retrieval instructions. Reference upstream skills rather
than vendoring their maintained source. Do not silently use branch tips or a
private local fallback. A pin that cannot be retrieved is a recovery gap.

Test a fresh checkout with only declared prerequisites and no author-specific
paths or caches. Private credentials/configuration, if an integration needs
them, remain in separately backed-up private custody; commit safe schemas and
setup/recovery instructions, not secret values. Never call a laptop-only commit
or local candidate a backup. Verify remote publication and recovery separately.

## Licence and contributions

Original contributions are GPL-3.0-or-later; see [LICENSE](LICENSE). Retain
third-party notices and do not assume this licence applies to upstream work.
See [CONTRIBUTING.md](CONTRIBUTING.md) for the release checks.

Assisted-by: Briar.

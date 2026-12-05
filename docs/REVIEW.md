# Development review and known limits

## 5 December 2026 — planning and decision-question migration

Two additional independent guidance packages bring the collection to twelve:
project-management and ask-multiple-choice. Planning includes requirements/scope,
non-negotiables, full-delivery estimates, dependencies/capacity and source-linked
acceptance, with issue and header-only delivery-record templates. Questions
preserve small useful choices, actual visual referents, no invented answers and
the distinction between clarification and execution authority.

All required first-party references/templates and dependency declarations are
included. Each new skill has no required executable/network/credential dependency;
actual trackers, question/visual surfaces and approval routes are separately
supplied and qualified host interfaces, not bundled implementations. Private
customer rules, contacts, historical cases, backend IDs/timeouts and authority
settings remain private. No human-agreement or approval-system redesign is made.
No installed caller, service, live feedback ledger or policy is changed.

Both added skills pass the existing managed static risk/execution/completeness
gates with complete declared coverage and no suppressions. Project-management
reports no findings. Ask-multiple-choice retains one MEDIUM EA2 finding at
score7/LOW: the phrase "no approval" occurs in "supplies no approval broker".
Source review confirms this describes an absent implementation, not permission
to bypass approval; the preceding text explicitly preserves all execution
authority, privacy, security, irreversible-action and review gates. The passive
recommendation remains needs-review, not a finding-free pass. No wording is
removed to silence the detector and no gate, threshold or baseline is changed.

The 19 repository packaging/regression tests pass, including standalone
synthetic-ledger tests inherited from the current public base. These use private
temporary synthetic state, not the user's feedback ledger. All twelve package
manifests remain guidance-only except the already-declared optional karma helper.

The selected review is honest local self-review, not independent/Preloop approval.
Required genuine current-head/current-base CI and protected non-admin merging
remain mandatory. Package/source tests do not establish graphical backend,
headless agreement, user acceptance or new-host installation. The existing ten
packages and their prior findings below retain their original scope; migration
of two additional procedures does not reopen or silently qualify them.

## Historical baseline — 1 December 2026

Local review, 1 December 2026. Assisted-by: Briar. This is not independent
security review, a released host integration or proof of enforcement.

## Package completeness

Ten skill directories contain their own entrypoints, required references and
ASE-profile dependency declarations. Guidance has no required executable or
upstream-skill dependencies. The optional karma ledger includes both first-party
Python files, a declared Linux/Python feature and private-recovery instructions.
No live ledger, personal incident history, private registry or deployment settings
are part of the packages. Host-policy registry/authority adapters remain with the
host; this collection does not implement or replace them.

The repository validator checks package boundaries, required files, dependency
declarations, private-source markers and unsupported ledger-platform claims.
It is a targeted packaging check, not a general secret detector or full schema
validator. Manifests also pass the existing ASE profile validator. The synthetic
tests cover clean-copy installation, missing dependencies/references/scripts,
symlinks, escaped links, accidentally bundled ledger data, the included ledger
tests and a standalone CLI round trip. No test needs private feedback or an
author-specific path. Remote fresh-checkout/CI results belong to the exact
published revision; do not infer them from this document alone.

## Static scan triage

No HIGH/CRITICAL finding or configured score-threshold failure was observed.
No suppression or new baseline was added. The original action-risk-colour
package has one LOW finding (score7). Four new guidance packages score0.
Karma-feedback scores23 with three MEDIUM findings, reviewed as follows:

| Rule | Finding | Local disposition |
| --- | --- | --- |
| LP3 | No custom `permissions` frontmatter field | Do not invent a nonstandard Agent Skills field. The declared feature, included code and setup docs explicitly describe private local-state access; network/credentials are empty in the dependency manifest. The caller must enforce current authority. No permission enforcement is claimed from metadata. |
| EA2 | “do not ask the user” | The actual sentence avoids repeating an already explicit feedback reason; surrounding instructions require explicit user intent, forbid guessing and preserve host authority. It is not approval for unrelated/high-impact actions. |
| PE2 | “run as root” | The actual instruction says **Do not run as root**. No privilege elevation command or requirement is provided. |

These are reviewed findings, not scanner suppressions or proof that arbitrary
future edits are safe. Recheck affected evidence when relevant source changes.

## Remaining boundaries

- The ledger helper is a local single-user tool, not an authority verifier,
  sandbox, tamper-proof log, multi-user store or hostile-host boundary.
- Private ledger backup/restore is documented, not configured or tested against
  a person's actual backup. Append retries are not automatically deduplicated.
- Guidance works independently of the helper; Windows helper support is not
  claimed. The runtime declaration must not silently expand with a platform edit.
- Source publication does not retire an installed private implementation.
  Preserve useful private host policy, review the replacement, update callers
  and verify the actual cutover before claiming one active maintained source.
- No periodic reflection, automatic feedback collection, telemetry, runtime
  permission change or execution admission is installed by these packages.

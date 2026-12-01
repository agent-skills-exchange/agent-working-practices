# Development review and known limits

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

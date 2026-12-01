# Selected delivery cases

Batch related checks against a named source/artifact, matching environment and
fixtures. Reuse safe warm setup, but isolate accounts/roles and reset mutable
state where necessary. Return a concise exception summary rather than bulk logs.

Separate required acceptance from optional hardening. More passing tests do not
establish delivery. A failed verifier is not proof the underlying service failed;
investigate the verifier before discarding completed work.

- Confirm the actual executor before diagnosing reachability or utilisation.
  A local machine, remote host and container are not interchangeable.
- Warm APIs and streaming output can avoid repeated heavy-tool startup. Use the
  established tool route; never silently change engines, versions or hosts.
- If something worked and then broke, inspect relevant source/config changes
  before blaming the platform. A rollback still needs its governing authority.
- A full operating-system image build may be an integration check, not an
  efficient inner loop. Use the domain's approved staged testing sequence.
- Perform agreed digital checks before physical trials, but do not claim they
  prove fit, durability or other physical behaviour.
- Use authenticated completion events and bounded summaries instead of repeated
  model-driven status reads. Starting a job does not authorise monitoring it.
- Paid comparisons or repeated experiments need their own explicit scope.

The relevant domain owner supplies device, host, timing, shared-resource and
release requirements. This document contains no deployment addresses, accounts,
credentials or mandatory external tooling.

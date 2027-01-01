---
name: poka-yoke
description: Prevent wrong next steps caused by ambiguous failures, lookalike controls or false-ready signals.
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Poka-yoke

Make the wrong next step hard: name the prerequisite, its observable pass
signal and the failure class it distinguishes. Keep domain sequences in their
existing owner rather than growing a universal table here.

Use when one symptom could mean two different failures, flags look alike,
credentials are stale after recovery, or transport success is mistaken for
application readiness.

## Lightweight development testing

Complete the selected test and necessary covered repairs, then stop at its
observable boundary. Do not make unrelated cases, publication or historical
reconstruction prerequisites unless an applicable gate really requires them.
Name a blocking dependency precisely; do not repeatedly restate the same fix.

For equipment explicitly designated for development, follow its actual host
authority rules and use the smallest test that answers the acceptance question:

1. Verify the intended target, connection and electrical compatibility. Use a
   known compatible baseline if the installed firmware is uncertain; do not
   require historical reconstruction without a relevant preservation need.
2. Check boot/basic communication and batch related finite cases. Use the normal
   update path for update tests; a programmer is not automatically needed for
   every update. Check supported discovery/update paths before changing hardware.
3. Record target, candidate/baseline identity, action, expected/actual result and
   relevant evidence. Repeat setup only when an assumption changed.
4. Recover a stuck development target using an authorised known build when
   appropriate. Capture useful failure evidence first. Recovery of the bench
   does not make a failed rollback or product-lifecycle test pass.
5. Batch fixes, affected retests and required final checks. Do not request
   per-test permission when verified scope already covers the operations.

Preserve correct-target, electrical, exclusive-resource and bounded-operation
checks, protected credentials, calibration, boot/update signing and security
controls. Production/customer devices and irreplaceable data retain their
separate preservation and recovery requirements. A development label itself
grants nothing; do not import another host's development-device exception.

Keep agreed bench interfaces ready unless the test, fault, operator or actual
resource agreement requires a change. Release operation locks and temporary
clients without undoing explicit operator choices or shutting down a shared
working interface. Device counts and channel counts are different facts.

Reuse a private, short-lived authenticated transport where the host supports
it. Retain strict peer identity checks, approved credentials and per-operation
locks. A warm connection is not authority, target readiness or a resource lock;
do not change global transport settings or start services merely to save time.

An authorised development reset may clear replaceable configuration; it does
not remove compiled identities or authorise security bypass. Separate physical
reachability, authenticated discovery and updater readiness. Secure replacement
should use supported reset/re-onboarding, preserve manufacturing identity,
calibration, channel meanings and signed boot/update, reject the retired owner
and recover from interruption. A new handshake alone does not prove that lifecycle.

## Controlled evidence

Protect the project's explicitly agreed **Non-negotiables** with meaningful
regression tests wherever they can be automated, and the relevant integration
or hardware evidence where the project's acceptance requires it. Use the same
project-owned requirements record; do not invent a second list or universal
hardware gate. State any requirement that is not yet covered by a test.

Keep an identifiable baseline independent of the changed implementation.
For example, protocol compatibility tests must check all supported formats
against independent baseline fixtures: identifiers, lengths, payload packing,
field meanings and optional-field presence. Plausible
decoded values or tests that merely mirror the new implementation are not
compatibility proof. Retain the guards in future applicable releases; change
their expectations only for an explicitly approved requirement change,
with the old baseline and decision retained. Tests are evidence within their
scope, not proof of runtime enforcement or physical acceptance.

1. Define the question, controlled input, observable result, failure criterion
   and finite duration. Successful command exit alone is insufficient.
2. Use isolated fixtures where useful, then the smallest relevant integration.
   Simulation proves its scope, not physical behaviour. No universal test order
   is implied; follow actual domain prerequisites.
3. Save source/artifact identity, configuration, environment, input, invocation,
   measured result, evidence and limitations in the existing project record.
   Keep private captures private. A later artifact needs its own identity.
4. Add meaningful uncertainty in controlled stages. State what changed and what
   the previous stage proves. Advance only after actual prerequisites pass;
   intentional fault injection needs a stated expectation and applicable scope.
5. On failure preserve evidence, isolate the changed variable and correct a
   demonstrated cause before retrying. Reuse unchanged valid proof.
6. Validate the requested end state. Distinguish fixture, simulation, physical,
   realistic-use, recovery and duration results. A short happy-path run does not
   prove long-term reliability. Record final state and cleanup for live tests.

## Regression bisection

When a previously passing test fails after a change, compare the last pass and
the first failure before adding fixes or redesigning the pipeline. This is a
task-focused diagnostic, not permission to start a test matrix or repeat live
operations. Use the existing project record and reuse unchanged valid evidence.

1. Freeze the last passing baseline and failing candidate: source/artifact
   identities, inputs, configuration, environment, process topology, resource
   bounds and the same observable acceptance criterion. Keep the known-good
   path recoverable; preserve the failed run and reconcile any side effects.
2. List the actual differences, not just the intended feature. Include data,
   adapters, process lifetime, framing, buffering, scheduling/backpressure,
   credentials/routes and wrappers. A change called "live input only" may
   actually change several of these. Do not blame the new input without evidence.
3. Choose the smallest authorised comparison that separates plausible causes.
   Keep everything else fixed. Where changes are separable, split the suspect
   set and test a compatible subset; for a small set, change one factor at a time.
   For example, feed a frozen known-good fixture through the new process path
   before adding external live data. Prefer an isolated/local comparison when
   it answers the question; Git commit bisection is only one possible method.
4. Before each comparison state the one changed factor/subset, hypothesis,
   expected distinguishing outcomes, failure phase and stop/cleanup conditions.
   Record pass, fail, not started or inconclusive against the same criterion.
   A failed preflight must prevent launch, not merely print an error. Preserve
   safe phase/error evidence; do not hide every failure behind one generic exit.
5. Narrow from measured results, not intuition. Binary search assumes a stable
   reproducible boundary; interactions, incompatible subsets, flaky behaviour
   or environment drift can invalidate it. Report that uncertainty and choose
   one bounded discriminating comparison rather than declare a false culprit
   or repeat runs until green. Do not rerun an unchanged baseline just for ritual.
6. Once the smallest demonstrated cause is isolated, make the targeted fix,
   retain a regression check that would fail before the fix, and verify the
   originally requested integrated end state. A passing isolated component is
   not full delivery; do not change acceptance criteria to manufacture a pass.

Keep the baseline's safety, privacy and resource controls. Changing a limit or
guard is a separate, explicitly authorised variable, never a shortcut to green.
Comparisons retain actual scope, signing, review and CI requirements; consumed
or irreversible operations cannot be replayed as "bisection". No automatic
benchmarks, monitoring, new framework or unrelated testing starts here.

## Deployment, readiness and partial results

Check a release verifier's assumptions against the existing runtime before a
live operation: target, response representation, identity and working directory.
A broken ancillary check does not prove a broken service, but a mandatory gate
cannot simply be skipped. Preserve actual security and compatibility controls.

After failure establish the completed phase and reproduce the defect with a
bounded observation or isolated test. Fix the demonstrated cause before a live
retry. Reconcile uncertain effects; never replay a committed migration, cleanup
or irreversible step just to retest a final health check.

Separate transport, operating-system, installation and application readiness.
Stop dependent steps on a failed prerequisite. Verify expected artifacts exist
and parse; a printed path is not evidence that a capture succeeded.

After connection loss recover saved results and check process shutdown before
repeating the experiment. Keep partial evidence labelled partial; missing closing
references must not be presented as complete acceptance or an empty capture.

Use completion events and finite deadlines, not repeated model status reads.
See [Android examples](android-validation.md) only for Android work.

Field devices may lack physical recovery access. Use the product's authorised
self-recovery/update-confirmation design rather than assuming a lab reset is
a field plan. This guidance creates no operation, monitoring or publication
authority and waives no security, review, signing or CI gate.

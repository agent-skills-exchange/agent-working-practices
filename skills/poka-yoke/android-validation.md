# Android validation examples

These examples grant no device, root, security-change or publication authority.
ADB and device tooling are optional domain integrations, not dependencies of
the guidance package. Follow the actual device owner's approved tools and scope.

## Startup and artifacts

- Select the exact ADB serial and confirm the intended device/model. Wireless
  ports can change; transport failure does not establish root denial.
- Transport availability is not boot completion. Require a usable package
  manager and boot-complete state before installation. Prefer completion events
  with a finite deadline rather than a status-polling loop.
- Check installation success before permission changes or app launch. Stop
  dependent steps on failure and retain the failed phase.
- Inspect the relevant emulator/kernel log for startup failures. Verify actual
  guest memory rather than trusting a profile alone. Fixing allocation does not
  prove the remaining boot sequence succeeds.
- Require a UI capture to exist and parse before using node bounds. Preserve
  stderr and distinguish missing artifacts from a successful capture.

## Isolate effects

- Inspect build settings without emitting credentials. Debug builds may inherit
  production upload settings; use isolated test configuration where possible.
- If offline validation is required, verify the expected network isolation.
  Stop the test app before restoring connectivity. Do not publish credentials
  inside an application package.
- State emulator limits. A production emulator image is not physical-phone
  acceptance, and a userdebug image does not establish a non-rooted environment.

## Capture recovery

- Save phase, target, artifact identity/path, exit classification and cleanup as
  each phase completes. On transport loss reconcile saved output and logger
  shutdown before repeating a capture.
- Keep raw radio captures private. Missing synchronized closing references mean
  partial evidence even if earlier output was recovered.
- Match timestamp, serving identity and technology/subscription before comparing
  Android radio readings. One signal line may contain multiple technologies.
- Plausible values and API agreement are software cross-checks, not independent
  RF calibration. Do not invent scaling, validity semantics or sentinel values.

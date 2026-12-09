# Setup and limitations

Install the entire reviewed `guarded-tool-workflows` directory from an accepted
immutable revision. Do not install the rest of the collection or a running Briar
service just to use this skill. No network, credentials, external skills or
third-party Python packages are needed. Original first-party files are offered
under the repository's GPL-3.0-or-later licence; no upstream code is bundled.

Reading guidance is platform-independent. The optional helper and its synthetic
tests require preinstalled Python 3.11+ and Linux exposing `os.O_PATH`,
`os.O_NOFOLLOW`, `os.O_CLOEXEC`, `os.O_NONBLOCK` and readable `/proc/self/fd`.
Use your platform's approved Python provisioning route separately; no installer
or interpreter is bundled. Windows, macOS and Linux without these primitives
are not supported comparison targets. Missing primitives fail closed. There is
no network service, dependency download, activation command or compatibility
fallback. The helper is standard-library-only; no transitive Python lock exists.

Only compare explicitly authorised readable regular files. Use harmless fixtures
first, not credentials or customer data. Files can be large: comparison work is
bounded by the inspected sizes, not a fixed wall-clock guarantee. The host must
provide its approved runtime/resource boundary; this package is not a sandbox.
Receipt hashes are not encryption or an authorisation check. A trusted custom
dispatcher is an execution extension, not something to accept from a saved plan.

From this installed skill directory:

```sh
python3 -B scripts/test_guarded_tool_workflows.py
python3 -B scripts/guarded_file_pair.py /absolute/path/to/first /absolute/path/to/second
```

The tests create disposable synthetic files and never need real user data.
Package CI runs them from a standalone copy to catch private/sibling dependencies.
That is Linux/Python source qualification, not proof on every distribution,
architecture, host integration or hostile filesystem. Preserve required static
inspection, review, live authority and resource controls. Installation alone
does not prove an active agent has reloaded these instructions.

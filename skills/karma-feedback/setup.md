# Ledger setup and private recovery

Guidance works without Python. The optional helper requires **Linux and Python
3.11 or newer**, including standard-library `fcntl`, `os.O_DIRECTORY` and
`os.O_NOFOLLOW`. No pip packages, service, network or credentials are required.
Windows is not supported by this helper; other POSIX systems are not claimed
tested/supported here. Use your trusted OS Python installation; installing a new
interpreter is a separate host operation. Source reference: https://www.python.org/.

The default ledger is under the current user's private local state directory:
`.local/state/twp-karma/ledger.jsonl` beneath their home directory. Set
`TWP_KARMA_LEDGER` to select another private location. Keep it outside source
checkouts, synced public folders and shared workspaces. Do not run as root or
point it at another person's state. The helper is not a multi-user database,
authentication service or hostile-host boundary.

The included implementation locks ledger access, validates stored/input entries,
creates the immediate state directory with mode0700 and the ledger with mode0600,
and refuses symlink final targets for append. Parent paths and storage remain
part of the trusted host configuration; this is not full filesystem confinement.
Status/review are intended for the trusted private ledger, not arbitrary paths.
Do not imply cryptographic identity, tamper-proof history or off-host safety.

For standalone tests with synthetic temporary ledgers only:

```sh
python3 -B -m unittest discover -s scripts -p 'test_*.py' -v
```

Tests do not read or modify the default live ledger. Public release verification
must not use a real person's feedback as fixtures. The helper has no destructive
delete or history-rewrite command. Preserve failures and reconcile an uncertain
append before retrying; two invocations are not automatically deduplicated.

## Recovery without the original laptop

The scripts/tests and dependency manifest travel with this package. The private
ledger does not. Its owner must arrange an authorised encrypted/private backup
of the configured ledger and the minimum configuration identifying its location.
Keep the restore key separately recoverable from the laptop. Public setup docs
are not evidence that such a backup exists.

For a consistent snapshot, quiesce authorised writers or use the host's supported
consistent backup mechanism. Restore only to a private user-owned directory,
retain permissions, verify contents privately and test with a separate synthetic
ledger before resuming writes. Do not overwrite a newer ledger or replay feedback
to rebuild counts without reconciliation. No backup agent, synchronization,
state migration or default recording is installed by this package.

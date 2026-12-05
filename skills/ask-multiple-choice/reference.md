# Surface and response contract

The host integration must supply its actually supported interface, not a list
of fields invented by this guidance. Recover:

1. Approved channel/surface, authenticated caller binding and current scope.
2. Required question/context and stable option identifiers, recommendation and
   freeform/cancel semantics; actual option and image limits.
3. Supported dangerous-operation/action-class/accessibility labels.
4. Image/preview transport and evidence that actual pixels are shown when needed.
5. Wait, idle versus wall-clock timeout, engagement and stale-dialog lifecycle.
6. Response schema distinguishing selection, freeform, cancel, timeout, transport
   failure and stale/duplicate responses, with the current decision referent.

These are recovery inputs, not evidence that a specific backend implements them.
Do not substitute a normal question for action-bound approval. The host must
independently verify the relevant subject/resource/project authority and any
signature required for the proposed operation.

## Timeout and stale-dialog lesson

An indefinitely open question can outlive a host tool wait. A later answer may
then be entered into a dialog with no live recipient. A finite idle deadline
can avoid abandoned dialogs only if the actual backend supports coordinated
wait/close and engagement semantics. A hard wall-clock cutoff is not an idle
reset and can discard text being entered.

Use the host's verified lifecycle and privately configured values. A cancellation
or lost transport does not establish a selected answer. Reconcile the current
decision before a necessary re-ask; preserve user-authored chat answers and do
not start repeated setup probes, duplicate dialogs or automatic polling.

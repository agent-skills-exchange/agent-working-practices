# Delivery, acceptance and recovery

## Contribution and review candidate

Follow the actual target's template/style/test/licence/disclosure and human
signoff rules. Keep private fork branding and customer examples out of unrelated
public submissions. Prefer an artifact-first PR body so retries use the same
reviewed content; reconcile uncertain creation before retrying.

Keep the integration queue small: deliver ready predecessors or identify the
actual blocker before overlapping writes. Use separate working trees for
independent work; they do not isolate shared publication/deployment targets.
Do not split away required functionality to satisfy a guessed review quota.

Review binds repository, head, base, full diff/tree and applicable schema/result.
A changed candidate or base invalidates dependent proof, not every unrelated
test. Reuse unchanged exact-source evidence and repeat affected/mandatory checks.
Actual repository gates and signed restrictions remain binding.
An explicitly selected live project exception is not a general service-failure
fallback or permission to fabricate a review/status.

A required review is one gate even if several skills mention it. Specialist
review remains separately required only where the actual change/project calls
for it. A provider pause does not authorise a replacement human/provider gate,
remove protection or renew authority. Name the real failing phase and required
change rather than invent a workaround publisher.

## Testing and deployment

Begin with controlled inputs and observable results, then increase realism only
as the acceptance question requires. Preserve identifiable known-good source/
builds. Unit/simulation, bench, staging, production and user acceptance differ.
For requested web delivery, freshly navigate the actual environment and verify
the real role/viewport/download behaviour where relevant, not a local screenshot.

Reusable deployment logic should consume a validated exact-artifact/target
manifest rather than be copied for each release. Validate current/expected target,
artifact digests, signatures, compatibility, ownership and storage contracts.
A manifest is data, not execution authority. Product/production rollback applies
where required by its actual contract; do not impose production recovery features
on ordinary recoverable development. Firmware/update changes still need their
actual supported-upgrade and continued-update proof.

A changed transport, image format, boot/storage or security contract can require
changed logic and tests. Preserve historical qualification, originals and
concurrent work. A successful build, repaired dependency or submitted review is
not the requested deployment or delivery.

## Retire only exact authorised resources

Merge automation does not grant branch or worktree deletion. Check actual cleanup
scope, active use and complete recovery custody before removal. Preserve dirty,
untracked/ignored/nested work and unpushed commits; report retained work with its
owner/reason/next action rather than silently discard it.

For a specifically authorised remote branch deletion, bind repository/remote,
original ref and reviewed expected head; reverify live coverage and stop on
drift, default/protected/shared/long-lived branch or unexpected ownership.
Use the host-supported exact-head lease rather than unconditional deletion.
Read back once and reconcile an ambiguous response before retrying. Record the
original head as well as a squash commit for recovery. Local branches/checkouts
are separate resources and remain untouched unless independently covered.

Installed guidance neither configures auto-merge nor proves other chats adopted
it. A required check with a deprecated action runtime warning is not clean
workflow proof; validate changed actions against current supported runtimes.
Do not change workflow permissions, reviewers or protection merely to pass CI.

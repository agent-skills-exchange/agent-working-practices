# Native App setup and acceptance

Only perform setup when separately requested and covered. Verify current official
supported service/API behaviour before changing configuration; these procedures
are not proof a feature or CLI version is deployed.
Official documentation: https://docs.preloop.ai/guide/flows/restricted-ci/

## Exact target and shared-flow safety

Bind repository/provider identity, tracker/project, organisation flow, approved
model/runner, credential references, native App installation and action authority.
Check the App actually covers the selected repository and required publication
operations. Installation/admin access is not proof of Preloop source visibility,
platform posting or worker admission. No broad personal token or borrowed account.

Reuse the canonical organisation flow, not a flow per PR/purpose/retry. Pass
per-execution repository/head/base/diff inputs through supported interfaces;
an editable allowlist or local lock does not provide cross-host exclusion.
If shared settings must mutate, establish actual consumers and supported
concurrency protection first. Unknown coupling/drift stops the write.

Admission, clone selection, trigger events and posting are distinct changes.
Preserve unrelated consumers and paused states. Verify supported native opened/
updated/reopened/ready event filters, draft handling and supersession on update
without accidentally enabling an organisation-wide trigger.
Use the native read-only clone and validated complete result schema; configure
controller platform review without putting write credentials in the worker.
Security-posture changes need their exact before/after review and approval,
not an ordinary setup label. Preserve before-image and reject concurrent drift.

## Publication and merge evidence

Native automatic posting and supported manual idempotent recovery are separate
authorised operations. Where currently supported, the platform-review recovery
endpoint can bind execution, expected head/base, stored-result digest, flow
revision and evidence level. Verify the actual service contract; do not guess
an endpoint or weaken preconditions to recover a post.

Read back genuine actor/app, repository/PR, reviewed SHA, full findings and real
commit status, alongside required CI on current head/base. A display name, console
summary, status alone, successful execution or configuration save does not pass.
Strict base binding or an equivalent verified merge queue remains necessary.

A legacy protection rule requiring a different check must be resolved only under
specific authority, not satisfied with fake Actions/status output. Retain one
trigger/controller owner; no competing manual review or new publisher.
Prove a complete pilot before expanding rollout. Record actual accepted projects
and known gaps in their owning records, not an org-wide claim from one success.

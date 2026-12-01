# Host interface integration

The host owns the actual API, dangerous-operation controls and authority
verification. This document proposes presentation only. Check supported fields
before use; do not invent `action_class`, severity parameters or a rollout claim.

If the UI supports separate fields, preserve severity independently from action
class. If not, explain both in text. Keep existing dangerous-operation flags and
approval controls; a colour must never disable them or add a duplicate prompt
for work already covered by verified scope.

Use literal text for dynamic content, not executable markup. Keep secrets out
of briefs, logs and examples. Ensure the complete exact proposal is inspectable
without hiding material changes in expandable technical detail.

Use action verbs matching the effect: Send for communications, Capture for
credential input, Delete/Reset for destructive work and Apply for policy changes.
Do not label a file operation as sending a message. Provide accessible text
labels even if the UI also uses colour.

Suggested class tokens for an optional renderer are `file`, `secrets`, `comms`,
`destructive` and `policy`. These are not a portable API contract. A host may
use a different supported representation and still apply the guidance.

Rendering tests and readable briefs do not prove signing, admission, revocation
or live operation enforcement. Installation is not evidence that another host
or already-running chat adopted the rendering rules.

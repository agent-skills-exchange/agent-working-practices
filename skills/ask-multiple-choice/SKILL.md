---
name: ask-multiple-choice
description: Ask small useful decision questions through the host-approved surface, with clear options, visible referents and no invented answers.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Ask useful decision questions

Use for a genuinely unresolved choice whose answer could materially change the
aim, scope, constraints, risk or acceptance. Start with existing instructions and
settled decisions. Several tool options alone are not a reason to interrupt.
Useful clarification is welcome; do not guess simply to avoid a question.
Read [surface and response contract](reference.md) and [host setup](setup.md).

Default to one important question, or a small related set when that avoids
needless interruption. Put the question most likely to simplify the work first,
before elaborating plans its answer could invalidate. Respect a requested fuller
questionnaire; this is a flexible attention guideline, not a fixed cognitive
limit, dialog quota or reason for repeated prompts.

## Prepare a decision the person can answer

- Ask briefly and explain why the choice matters in one or two sentences.
- Put the actual decision referent in the approved surface: the text being
  confirmed, destination or relevant preview, not merely a vague description.
- Offer a small useful set of distinct options, identify a recommendation and
  its trade-off, and preserve the supported freeform/other route. Use named
  roles rather than ambiguous first/second-person wording when actors differ.
- Separate structural/content choices from visual selection where they need
  different decisions. For judging stills/slides/geometry, show the actual
  rendered image or option diagram in the decision surface. Text claiming an
  image was shown is not a visual review. Use only authorised data.
- Retain the host's dangerous-operation, action-class and accessibility labels;
  do not invent unsupported API parameters or claim colours render everywhere.

## Use the actual host contract

Use the configured, approved question surface on the current communication
channel. Backend name, API fields, caller identity, supported images/options,
timeouts and channel rules belong to private host integration, not universal
defaults. Do not copy credentials, install/activate a backend or move a private
question to another channel merely because this procedure was loaded.

Match the question lifetime to the supported wait and response semantics.
Idle-reset and wall-clock deadlines are different; do not claim a backend has
engagement-aware extension unless verified. Avoid a dialog outliving its waiter
and silently losing an answer. Missing required surface/image support is a
concrete capability gap, not permission to fabricate a working dialog or pixels.

Consume the actual response. Cancellation, timeout, transport failure and a
selected answer are different. Never invent a choice from silence or treat a
stale response as current. Preserve freeform meaning instead of polishing it
into a different aim. If the person says they will answer in chat, reconcile
that explicit answer and the outstanding dialog through supported mechanisms;
do not infer an answer from the dialog closing. Ask again only when a necessary
choice remains unresolved, not as an automatic retry loop.

## Clarification is not authority

A question answer can clarify the user's aim; it is not cryptographic action
approval, account admission or permission to widen scope. Verify execution
authority through the host's actual mechanism. Routine actions already covered
by a verified project grant do not need another permission question, but live
authority, privacy, security, irreversible-action and review gates still apply.
This procedure changes none of them and supplies no approval broker.

No periodic questioning, monitoring, background reflection or human-agreement
redesign starts here. Installation, host discovery and active-chat reload are
distinct; a guidance checkout proves none of the backend's runtime behaviour.

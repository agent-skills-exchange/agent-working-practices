# Contributing

Keep each skill optional, narrowly triggered and independently usable. Keep
required reference files inside that skill directory. Avoid copied host policy,
private examples and hardcoded accounts, paths, services or identity rules.
Host policy owns authority; public guidance must not weaken it or claim a runtime
gate exists merely because documentation describes one.

Before release, review the complete package, licence/provenance, changed
behaviour and dependencies. Run the validator, unit tests and the applicable
static skill-security scan; triage findings without manufacturing a baseline.
Use the project's explicitly agreed review process and required CI. No specific
review service, human approval rule or authority broker is bundled here.

Include every required first-party script/reference/asset in source control.
Keep shared helpers in one canonical versioned location; do not copy helpers
between skills. Required external skills/software need reviewed immutable pins,
integrity/licence records and reproducible retrieval. Do not vendor upstream
skill bodies. Update dependencies.json when the dependency closure changes.

Verify a clean-checkout installation, affected links and host compatibility.
Verify the exact source has reached the canonical remote before describing it
as recoverable. Keep private configuration and credentials in independently
recoverable private custody, with safe public setup examples where necessary.
Document any unavailable dependency or recovery prerequisite honestly.

Maintain one public canonical implementation per skill. A migration updates
callers and aliases only after publication and validation, then retires the old
maintained implementation. Never discard unrelated changes or private policy.
Installation does not prove that already-running chats reloaded the new source.

Disclose assistance with `Assisted-by: Briar` where applicable. Keep attribution
and third-party licence notices intact; do not import private repository history.

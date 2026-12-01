---
name: action-risk-colour
description: Distinguish action class from severity in short risk explanations and supported approval interfaces.
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Action-risk colour

Use when explaining a consequential operation. Show text labels as well as
colour; chat and accessibility tools may not render colour reliably. Do not tag
every ordinary status update or introduce another permission ceremony.

## Severity and action class answer different questions

| Severity | Meaning |
| --- | --- |
| GREEN — covered | A permitted observation or bounded work already authorised; normally no new permission prompt. |
| YELLOW — bounded change | New narrowly scoped development, publication or development-service authority. |
| RED — high impact | Security/trust changes, privileged credential administration, destructive/production work or comparable exposure. |

Judge actual effects, accessible privileges, reversibility and the host's policy,
not the command name. Read-only use with unrestricted privilege is not
automatically low risk. A mixed request shows its highest material severity and
names the operation causing it. State uncertainty conservatively.

Green status creates no permission. A newly issued grant is not green merely
because its request is narrow. Colour, a dialog answer, account access or a
previous success is never authority proof. Preserve the host's required
cryptographic and runtime checks without adding or bypassing them.

| Action class | Meaning | Suggested hue |
| --- | --- | --- |
| FILE | Non-secret file/workspace changes | Blue |
| SECRETS | Credential capture, access or changes | Amber |
| COMMS | Messages, external posts and group sends | Teal |
| DESTRUCTIVE | Deletion, wiping, forced history rewrite or irreversible effects | Red |
| POLICY | Rules, allowlists, trust and governance changes | Burnt orange |

Do not soften an action class to make an operation look safer. Ordinary commits
are not automatically destructive; a force-push can be. A policy change can
still have high severity. Add no new API parameter or rendering claim merely
because this table describes an intended presentation.

## Brief explanations

Use one to three concrete risk statements at the actual decision point:

```text
Risk [FILE]: replaces the selected generated report, preserving its source.
Risk [COMMS]: publishes the reviewed message to the named group.
Risk [DESTRUCTIVE]: rewrites remote branch history.
Risk [POLICY]: changes which accounts may request project actions.
```

Explain what, who/where, material change, expiry and exclusions concisely while
keeping exact scope inspectable. Do not hide material risk to fit a word target.
Do not repeat full technical hashes in a short brief when the full bound proposal
is separately available.

Use [interface guidance](reference.md) only when adapting a supported host UI.
This skill contains no approval server, GUI implementation or signing helper;
it must remain useful as text without any particular tool or service.

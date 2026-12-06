---
name: anticipate-delivery
description: Anticipate delivery dependencies, efficient CI builds and ordinary repairs before proposing scope or requesting authority.
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Anticipate the whole delivery

Use before project kickoff, scope agreement or a material workflow change. Do
not make this a recurring checklist or ask the user to do the planning.

Retain focus on the requested result: identify dependencies to deliver it, not
to turn delivery planning into a tooling or infrastructure project. Return to
the job after necessary dependency work; preserve required authority and safety
gates. The optional working-patterns skill owns the broader Retaining focus
guidance; this skill remains independently usable.

## P0: CI build efficiency

Optimise CI for actual elapsed time, not merely a green result. Build caching
of reusable toolchains and dependency downloads into every new CI workflow;
do not repeatedly install or download unchanged setup by default. Include this
in the delivery design, not as optional polish after slow builds are reported.

On self-hosted runners, use persistent runner-local cache storage rather than
downloading remote cache archives on each run. Provision the required storage
and job access within the approved runner scope. Do not silently substitute a
remote cache when local reuse needs an unresolved resource or security decision.
Hosted runners may use their supported managed cache mechanism.

Design version/toolchain/lockfile keys, verification, permissions, trusted cache
publishers, invalidation and cold-cache recovery upfront. Keep credentials and
private runtime data out; do not share unverified mutable executable toolchains
or build outputs across trust boundaries. A local mount alone does not establish
isolation. A cold miss may fetch pinned upstream inputs into approved storage;
that is different from repeatedly downloading a cache archive.

Use the necessary real builds to identify queue, setup, download, extraction,
compilation and test costs. Compare like-for-like cold and warm outcomes before
claiming a speedup: a cache hit or larger cache can still make CI slower. Cache
useful inputs, not everything indiscriminately. If nothing is reusable, document
that concrete exception rather than inventing a cache or skipping the design.

When repeated toolchain setup dominates slow CI, prefer an approved, versioned
prebuilt toolchain image over reinstalling tools or repacking whole SDK trees
on every run. Pin consumption to a verified immutable digest. Build images for
intentional toolchain changes, not each application commit. On self-hosted
runners reuse persistent local Docker layers; keep mutable project dependency
and task-output caches separate, verified and job-private.

Publish trusted images only from reviewed, accepted source through the approved
publisher with least-privilege permissions. Use a minimal allowlisted context;
exclude application source, private assets/dependencies, credentials and runtime
data from image contexts and layers. Retain toolchain version/checksum checks,
provenance, invalidation and a known-source cold recovery path.

Choose the registry and image visibility deliberately. Check the selected
account's repository limits and available credential scopes before designing
publication. A generic image containing only public build tools can be public
when the user explicitly selects that visibility; do not require a paid private
repository for an approved public toolchain. Public pulls may need no credential;
keep publishing credentials narrowly scoped and separate from consumption.

Public image layers can be copied permanently. Before publishing, inspect the
complete allowlisted context, image history and installed inventory: application
source, private dependencies, media and credentials must be absent from every
layer, not just deleted in a later layer. Keep project caches separate and
private. If visibility, registry or credential scope changes, reconcile existing
approval with the exact resulting scope before acting. A blocked private plan
does not authorise a public fallback, billing change or broader token.

Include image build, pull and unpack, cache capture and restore, cleanup and
retained storage in the comparison. Report one-time image production separately
from recurring cold/warm job totals. Images do not fix queue contention and
do not inherently save time; choose this route from measured costs, not from
a green build, layer hit or longer timeout.

Preserve required tests, review, genuine current-source CI, checksum/lockfile
validation, privacy, runner capacity and security controls. Do not gain speed by
skipping gates, extending timeouts or changing executors without approval. Use
existing timings and records; this P0 starts no recurring audit or benchmark.

## Work backwards from finished

1. Trace the outcome to the user's actual instruction. Define finished: tested
   source, required review/CI, publication, deployment or merge only as requested.
   A prepared candidate or working dependency is not delivery.
2. Identify necessary repositories, workspaces, actual executors, fixtures,
   dependencies, credential consumers, reviewers and publishers. Reuse relevant
   evidence; do not inventory unrelated resources. Before publication inspect
   the complete outgoing history/diff, not just staged files.
3. Inspect a named working sibling setup before inventing infrastructure. Check
   actual service capabilities and the trusted completion route. Reusable code
   does not transfer credentials, project admission or authority.
4. Anticipate normal corrections: failed startup, credential expiry, missing
   identifiers and parser/tool incompatibility. Include diagnosis, repairs and
   validation where appropriate. New identities, hosts, privileges or security
   changes are not ordinary repairs merely because they would unblock work.
5. Separate necessary supported work, optional/different work and exclusions.
   Prediction is not permission. Do not request speculative blanket authority
   or assume destructive cleanup, external sends or production publication.
6. Compare the workflow with the host's original live authorization. Present
   known missing rights together, including necessary exclusions. Do not call
   an agent-selected omission the user's preference.

## One complete scope, not repeated permission requests

Cover known implementation, ordinary repairs, review corrections, verification
and requested delivery in one realistically time-bound project agreement. Bind
the actual resources, operation classes, executing subjects and locations using
the host's supported authority mechanism. Unknown future workers do not inherit
authority merely by joining a project.

Verify current coverage at execution. Covered work needs no duplicate permission
prompt. Expiry/revocation, a new subject/resource/privilege or an uncovered
high-impact operation remains a real boundary. Never amend issued grants,
silently renew them, combine them to expand rights or bypass runtime gates.
Final publication/review still binds the actual candidate and applicable checks.

Include requested recoverable retirement of obsolete work only when its scope
and ownership are clear. Preserve primary/shared work and unrelated changes.
Do not perform destructive cleanup simply because delivery is complete.

## Make the decision brief useful

State what, who/where, material change, expiry, exclusions and specific risks.
Keep exact bindings inspectable. Ask only unresolved choices that could change
the outcome, not whether to repeat an already-authorised step. A dialog answer,
account name or colour is not cryptographic authority proof.

Learn from concrete omissions by correcting the existing workflow owner under
its required approval. Do not create a new ledger, routine audit or reflection
job. Do not claim reduced time, prompts or cost without observed evidence.

Regression examples: publication omitted from an installation-only scope;
credential custody discovered late; a covered runner needing ordinary recovery;
a genuinely new privileged executor that must still be denied until admitted.

This skill plans coverage. It issues no grant, changes no permissions and waives
no host security, privacy, signing, independent review or release requirement.

# Source notes

The guidance and helper are original first-party work inspired by the public
[HarnessMinusMinus project](https://github.com/microsoft/HarnessMinusMinus).
No framework code or upstream skill body is copied, installed or required.
The link is explanatory background, not an immutable dependency or a claim that
the upstream implementation or its licence has been audited here.

This intentionally small implementation supports just inspection and comparison
of one already-selected regular-file pair. It does not expose framework callback
hooks, capture or learn workflows, dispatch arbitrary tools, or cache permission.
No performance, token or billing improvement is claimed without measurement.

The bundled tests accompany the helper in the same standalone skill directory.
Their temporary files and fault injection are synthetic, not a live workflow
installation or a security approval. Preserve upstream attribution and rights
if a future separately reviewed change actually introduces an upstream dependency.

Assisted-by: Briar.

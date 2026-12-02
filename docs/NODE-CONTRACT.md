# PSBBV Node Manifest and API Contract v1

This document defines the boundary between the PSBBV Core repository and the six independently maintained capability-node repositories. The authoritative JSON Schema is [psbbv-node-manifest.schema.json](../schemas/psbbv-node-manifest.schema.json). Each node repository keeps an identical pinned copy so its CI can validate offline.

## Version fields

These fields have separate responsibilities and must not be conflated:

- `manifestVersion: 1` identifies the JSON manifest shape. Increment it only when the manifest schema itself changes incompatibly.
- `apiVersion: "1.0"` identifies the Core-to-node interface contract. A breaking change to registration, lifecycle, capability invocation, state or error semantics requires a new API major version.
- `version: "x.y.z"` identifies the individual node implementation release. It may change without changing the manifest or Core API.

Core must reject an unknown manifest version or unsupported API version. A node must not be marked ready merely because its manifest parses.

## Identity and ownership

The six capability domains are Games, Applications, Media, Network, Downloads and System. Each node has one stable reverse-domain identifier under `factory.spdw.psbbv.<domain>`. IDs are unique across the suite and are not display names.

Core owns global navigation, focus, application lifecycle, node discovery, compatibility checks and permission enforcement. A node owns only its declared domain data and operations. Nodes must not duplicate Core navigation or silently take ownership of another node's data.

## Manifest requirements

- `category` is one of the six node domains.
- `platforms` is a unique, non-empty list of supported targets.
- `capabilities` are unique, namespaced operation identifiers (for example `media.playback`).
- `permissions` are explicit declarations from the schema allowlist; an omitted permission grants no access.
- `availability` is `planned`, `ready`, `unavailable` or `disabled`. Keep current unqualified nodes at `planned`.
- `runtime.kind` is `builtin` for the current integration baseline. Other runtime kinds are declarations only until Core implements and reviews their execution boundary.
- Optional compatibility bounds constrain the host versions on which a node may register.

Unknown fields are rejected. Do not put credentials, user paths, executable shell strings, download payloads or untrusted code in a manifest.

## Registration and failure semantics

1. Core reads a bounded manifest and validates it against the pinned schema.
2. Core verifies unique node ID, category ownership, API compatibility, platform and permission declarations.
3. Invalid, duplicate, unsupported or disabled nodes become unavailable with a visible diagnostic; they are never partially registered.
4. A node reports explicit pending, ready, unavailable and error states. It must not simulate network, download, media playback, installation or system-operation success.
5. Node failure must not break global navigation or prevent other valid nodes from loading.

Network and Downloads nodes must distinguish transport completion from verified payload integrity. System mutations require an explicit user preview and confirmation. Read-only diagnostics remain separate from mutation APIs.

## Test and release gates

- Every node CI validates its manifest against the same schema and tests its stable ID, category, API version, capabilities and conservative availability.
- Core CI validates the federated ownership map and the authoritative schema.
- Integration CI must exercise registration, duplicate-ID rejection, unsupported API handling, capability/permission denial and node failure isolation.
- VitaSDK builds prove compilation and VPK structure only. Physical Vita tests must separately record model, firmware, SDK revision, build hash, controller/focus behavior, memory and recovery.
- A node may move from `planned` to `ready` only after its implementation, integration and target-device acceptance criteria are met.

## Current pinned copies

At the 2026-11-29 audit, all six node repositories had byte-identical copies of the manifest schema (Git blob SHA-1 `624f8a3e5d5363be480489a955157b7b11900fda`). Keep that invariant during future schema changes and update all six copies in the same reviewed integration cycle.


## Manifest collection constraints

The Core schema treats the platforms, capabilities and permissions arrays as sets: each must have unique entries and a bounded item count. Node validators should include negative fixtures for duplicate entries so the contract remains enforced even when a node carries a pinned schema copy. A schema-valid manifest still does not prove that the declared capability is implemented or available on a physical Vita.

## Domain capability and permission matrix

| Node category | Capability namespace | Explicit exception | Allowed permissions |
|---|---|---|---|
| Games | `games.*` | None | `storage.private`, `storage.shared.read` |
| Applications | `applications.*` | None | `network.client`, `storage.private` |
| Media | `media.*` | `network.source.connect` | `media.read`, `network.client`, `storage.private` |
| Network | `network.*` | None | `network.client`, `storage.private` |
| Downloads | `downloads.*` | None | `network.client`, `storage.private`, `storage.shared.read` |
| System | `system.*` | None | `storage.private`, `storage.shared.read` |

The authoritative JSON Schema enforces this matrix with category-specific `if/then` rules. Each node repository also keeps a pinned copy and a host regression test. A declaration remains only a request for a capability; Core must still check implementation readiness and runtime policy before granting it.

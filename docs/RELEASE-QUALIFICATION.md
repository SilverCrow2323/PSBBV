# PSBBV Core Release Qualification

## Product boundary

PSBBV Core is the single Vita-facing product and trust boundary. Media, Games, Applications, Network, Downloads and System remain separate capability repositories with their own scopes and versioned manifests; they are not six independent installers.

Core owns the federated node map, manifest validation, permission policy, navigation, lifecycle, diagnostics and the combined VPK distribution.

## Automated acceptance

- The six node repositories are listed exactly once in the Core map.
- Manifest version, API version and implementation version remain distinct.
- All six pinned fixtures match their repository identity and category.
- Capability and permission sets are unique, bounded and restricted to the Core schema.
- Nodes remain built-in and planned until the corresponding adapters are implemented and qualified.
- The shared schema snapshot hash is identical across Core and all six node repositories.
- Host integration tests and VitaSDK build complete without skipped validation steps being mistaken for success.

## Integration acceptance

1. Load each node independently and with the other five nodes.
2. Reject duplicate IDs, unknown fields, unsupported API versions and permission escalation.
3. Isolate a failing node without corrupting Core navigation or preferences.
4. Verify capability routing for Media, Games, Applications, Network, Downloads and System.
5. Produce one combined VPK with all required node resources and a reproducible manifest index.

## Vita acceptance

Record Vita model, firmware, storage layout, Core build and each node version. Test installation, first launch, navigation, low-memory behavior, node isolation, recovery and uninstall on physical hardware.

A green host workflow or VitaSDK build is not a physical Vita pass.

## Release target and blockers

Target: a single PSBBV Core VPK containing the six coordinated built-in nodes. Do not publish independent node VPKs.

Blocked until all six adapters are integrated, package contents are verified, and physical Vita qualification is recorded. Keep the node map and shared schema synchronized before preparing a release candidate.

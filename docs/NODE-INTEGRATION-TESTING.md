# Federated Node Integration Testing

## Why the fixtures exist

The six capability nodes are independently versioned repositories. Core cannot assume that a README link or a green node-local workflow proves that a manifest still fits the Core contract. This host-side fixture suite pins the six manifests observed from their default branches during the integration audit.

## Test coverage

`tests/test_node_manifest_fixtures.py` checks:

- exactly one fixture for each of Games, Applications, Media, Network, Downloads and System;
- stable repository name, reverse-domain node ID, category and API/manifest versions;
- the built-in runtime and conservative `planned` availability;
- category-scoped capabilities, including the reviewed Media-to-Network source-connect exception;
- least-privilege permission sets and duplicate rejection.

These are contract fixtures, not a live network fetch and not proof that the corresponding node code is implemented.

## Updating snapshots

When a node manifest changes:

1. Review the node's own manifest/schema validation and CI result.
2. Copy the reviewed manifest into `tests/fixtures/nodes/<category>.json`.
3. Update the expected identity/capability/permission assertions only with a reviewed Core contract change.
4. Run `python -m unittest discover -s tests -v`.
5. Coordinate schema/API changes across Core and all six node repositories; never silently widen a node's permission set.

## Remaining integration evidence

Host fixtures prove that the declared manifests match the reviewed contract snapshot. They do not prove runtime registration, capability dispatch, focus/lifecycle behavior, VitaSDK linking or physical-device behavior. Those remain separate Core integration and Vita hardware gates.

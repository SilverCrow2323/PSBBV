# Roadmap — PSBBV Core

## M0 — Product and contract foundation
- [x] Define Core ownership and separate the six capability-node repositories.
- [x] Establish native Vita, offline-first and honest-feature principles.
- [x] Add an automated check for the federated node map in the README.
- [x] Define the v1 node manifest schema and Core lifecycle/API contract; runtime adapter integration remains a later gate.

## M1 — Native shell
- [ ] Land the native application entry point, renderer and input loop after review.
- [ ] Implement focus/navigation lifecycle and safe node registration/removal.
- [ ] Add host tests for registry failure, node removal and navigation state.
- [ ] Build and inspect a Vita VPK with reproducible VitaSDK dependencies.

## M2 — Built-in nodes
- [ ] Integrate Games first, then Applications, Media, Network, Downloads and System through explicit contracts.
- [ ] Verify node capability/permission declarations against Core policy.
- [ ] Keep unimplemented nodes visibly unavailable rather than showing simulated success.

## M3 — Device qualification
- [ ] Test 960×544 layout, controller/touch input, memory and frame pacing on physical Vita.
- [ ] Test offline startup, missing-node recovery, suspend/resume and repeated launch.
- [ ] Record Vita firmware, model, VitaSDK revision and VPK hash for each qualified build.

## Acceptance
Core remains navigable offline; every node has one owner and a versioned contract; failures do not strand global navigation; CI/VitaSDK evidence is distinct from physical hardware results; no proprietary payload or unsupported privileged operation is included.

## Release target
Keep the default branch at foundation status until native shell PRs are reviewed, merged and followed by a VitaSDK build plus physical Vita qualification.

## Evening integration evidence — 2026-11-28

- Verified [Core federated node-map workflow #46124522780](https://github.com/SilverCrow2323/PSBBV/actions/runs/46124522780) on `25c217b`.
- The workflow validated the Core's federated node map and its documented ownership boundaries.
- Remaining integration gate: build Core with Media, Games, Applications, Network, Downloads and System together, then exercise registration, focus transfer, lifecycle and failure handling on Vita hardware.

## Release readiness verification — 2026-11-28

- Workflow evidence: https://github.com/SilverCrow2323/PSBBV/actions/runs/46179965984.
- The federated `node-map` job passed on `b6e4d9e`. This verifies Core's node ownership map only. Combined Core + Media/Games/Applications/Network/Downloads/System build, runtime registration/focus/lifecycle and physical Vita validation remain open.


## Node contract v1 — 2026-11-29

- Published [the authoritative manifest schema](../schemas/psbbv-node-manifest.schema.json) and [Core-to-node API/lifecycle contract](NODE-CONTRACT.md).
- Separated manifest shape version, Core API version and node implementation version.
- Audited the six capability repositories: their pinned schema copies are byte-identical (blob SHA-1 `624f8a3e5d5363be480489a955157b7b11900fda`). Their own CI remains responsible for manifest validation; Core runtime registration and physical Vita integration are still open.

## 2026-12-01 — domain-scoped node security contract

- [x] Add category-specific schema rules for Games, Applications, Media, Network, Downloads and System capability namespaces.
- [x] Enforce a least-privilege permission allowlist per node category, including the single reviewed Media-to-Network capability exception.
- [x] Add Core regression coverage and publish the matrix in NODE-CONTRACT.md.
- [ ] Synchronize all six pinned node schema copies and run each node's own manifest workflow before Core runtime integration.


## 2026-12-01 — federated schema snapshot lock

- [x] Pin the local manifest schema to the shared Core Git blob 847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f.
- [x] Add a host regression that fails if this repository's schema copy drifts from the coordinated snapshot.
- [ ] Update Core and all six nodes together for any future schema revision; keep manifest, API and implementation versions distinct.


## 2026-12-02 — coordinated PSBBV schema snapshot

- [x] Record the coordinated v1 schema snapshot shared by Core and all six capability nodes (Git blob SHA-1: `847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f`).
- [x] Add a standard-library regression test that computes the Git blob identity from the checked-in bytes and fails on local schema drift.
- [ ] When the schema changes, update Core and all six node copies and their expected snapshot digest in one reviewed integration cycle.
- [ ] Complete runtime registration and physical Vita validation separately; schema parity does not prove node implementation readiness.

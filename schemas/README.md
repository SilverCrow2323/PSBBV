# PSBBV node manifest schema

This directory contains the authoritative v1 node manifest contract for the PSBBV Core and its six capability repositories:

- PSBBV-Media
- PSBBV-Games
- PSBBV-Applications
- PSBBV-Network
- PSBBV-Downloads
- PSBBV-System

Each capability repository carries a pinned byte-identical copy at `schemas/psbbv-node-manifest.schema.json` and validates its own manifest offline. When this file changes, update all six copies in the same coordinated change set and verify their Git blob IDs match this source.

The schema constrains category-specific capability namespaces and permission sets. It validates metadata shape only; it does not prove that a node implements its advertised features, that a provider is reachable, or that a native PS Vita operation is safe.

The schema URL is the stable GitHub Pages path declared in its `$id`. Until this Core change is merged and Pages serves the file, the pull-request branch is the review source.

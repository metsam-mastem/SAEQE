# Monorepo Migration Package

This package governs the consolidation of the accepted project portfolio into the sole SAEQE Git repository.

## Controlled documents

- [SAEQE-MIG-001 — Monorepo Migration Charter](SAEQE-MIG-001-MONOREPO-MIGRATION-CHARTER.md)
- [SAEQE-MIG-002 — Repository Collection and Transfer Guide](SAEQE-MIG-002-REPOSITORY-COLLECTION-GUIDE.md)
- [Initial Migration Register](REGISTRY.md)
- [Migration Receipt Schema](schemas/migration-receipt.v1.schema.json)

## Tooling

- [Bash source collector](../../tools/migration/collect-saeqe-sources.sh)
- [PowerShell source collector](../../tools/migration/collect-saeqe-sources.ps1)

## Current boundary

The charter and collection scripts are preparation artifacts. They do not prove that source code has been imported, history preserved, tests passed, or upstream repositories retired. Each source remains authoritative until its migration receipt reaches VERIFIED and the retirement gate is met.

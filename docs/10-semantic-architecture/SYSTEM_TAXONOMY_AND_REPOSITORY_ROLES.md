# System Taxonomy and Repository Roles

**Document ID:** SAEQE-DOC-TAX-0001  
**Version:** 0.1.0  
**Status:** INITIAL TAXONOMY BASELINE — repository roles are preliminary unless marked otherwise.

## 1. System-of-Systems hierarchy

| Level | Class | Meaning | Example |
|---|---|---|---|
| L0 | Ecosystem | Governed federation of systems | SAEQE System-of-Systems |
| L1 | Platform / System | Independently governed product or system | SAEQE, EKTA, KAAVAAK |
| L2 | Subsystem / Capability Domain | Bounded responsibility within a system | SAEQE Knowledge, SHEED illumination |
| L3 | Service / Worker / Agent | Executable responsibility with an interface | source intake worker |
| L4 | Component / Module | Deployable or testable implementation unit | parser, validator |
| L5 | Data / Evidence Item | Typed record with provenance and lifecycle | QATRE evidence item |

A level is a classification aid, not a claim that the system has already implemented every layer.

## 2. Functional domains

1. **Governance and command:** identity, policy, approvals, decisions, portfolio registry and integration contracts.
2. **Flow and execution:** orchestration, state transitions, task routing, workers and execution evidence.
3. **Discovery and source acquisition:** search, scouting, intake, provenance capture and source qualification.
4. **Knowledge and semantics:** taxonomy, ontology, controlled vocabulary, knowledge graph, indexes and evidence.
5. **Specialist knowledge systems:** engineering, aerospace, devices, incident learning and other bounded domains.
6. **Production and simulation:** software, hardware, spatial, media and creative realisation.
7. **Illumination and experience:** user interfaces, dashboards, maps, explainers, visual projections and observability.
8. **Assurance and learning:** verification, validation, safety, security, quality, incident analysis and corrective action.

## 3. Repository role register

| Repository | Canonical role | Taxonomy placement | Status / constraint |
|---|---|---|---|
| SAEQE | System-of-Systems host; lightning/continuity platform | L0 / L1 governance, integration, memory and orchestration | CONFIRMED as integration host; runtime not claimed |
| EKTA | General engineering knowledge atlas | L1 specialist knowledge | CONFIRMED role from repository README |
| KAAVAAK | Aviation/aerospace knowledge atlas and scout/source registry | L1 specialist knowledge + discovery | CONFIRMED repository exists; domain role confirmed |
| 4 | SSG — Symbolic Systems Grammar; graph-first semantic model | L1 knowledge/semantic infrastructure | Preliminary; integration contract required |
| Project-Harvester- | Source discovery and archive intake | L1/L2 discovery | Preliminary; no automatic source trust |
| SssssssskiLLL | Repository intelligence archive and comparative upstream research | L1 research/source intelligence | Preliminary; provenance required |
| GTC | Gadget, device, component and repair knowledge | L1 specialist knowledge | Preliminary |
| CORE-ON | Source-grounded Qur'anic research library | L1 specialist knowledge | Strict editorial/source boundary; no cross-domain inference |
| Dev-Factory- | Local-first software development factory | L1 execution infrastructure | Private repository; independent lifecycle |
| 1 | SOVEREIGN Workbench: UGI and SOVEREIGN OS engines | L1 development/workbench | Keep engine boundaries and integration contract |
| JARYAN | Flow/workbench concept for work orchestration | L1 flow/execution | Project/repository mapping UNVERIFIED in current inventory; JRYAN variants must not be conflated |
| SHEED | Illumination, visualisation, explanation and insight | L1/L2 experience/observability | Semantic reservation only; repository was empty at last inspection |
| HAA-D-3 | Accident/incident learning and causal investigation | L1 specialist safety/assurance knowledge | Owner-directed semantic mapping; README legacy label “Neural Odyssey” requires migration; acronym unknown |
| HAD3 | Reserved alias/spelling for HAA-D-3 semantic family | Alias registry only | No distinct repository verified |
| Atomic-Z-Customi-Z | Android-first 3D vehicle customisation workbench | L1 engineering/production | Independent product and release lifecycle |
| 3DCAP | Offline-first 3D capture and spatial-data studio | L1 engineering/production | Independent product and release lifecycle |
| HAA-D-3 (legacy content) | Historical Neural Odyssey research/creative work | Provenance / migration source | Preserve history; classify or migrate only through an explicit change record |
| STD | Studio & Technical Direction; local-first media production | L1 production | Preliminary |
| VINT | Media/reel intelligence | L1 production/analysis | Root-only evidence; content audit NOT RUN |
| RaYa | Unknown / incubating | Unclassified | Empty at last inspection |
| 2, 3, HTH, H2H, -JRYAN, JRYAN, RISMAAAN, KAAVAAK-, SHEED | Unclassified or empty repository placeholders | Incubation register | Do not assign operational capability without inspection |

The source-of-truth inventory remains [the Constituent Repository Register](../09-system-of-systems/CONSTITUENT_REPOSITORY_REGISTER.md). This taxonomy adds semantic roles; it does not replace repository evidence or grant write access to other repositories.

## 4. Knowledge-domain hierarchy

- **General engineering:** EKTA.
- **Aerospace and aviation:** KAAVAAK.
- **Devices and repair:** GTC.
- **Symbolic/structural semantics:** SSG (repository 4).
- **Incident and accident learning:** HAA-D-3, subject to reconciliation of legacy content.
- **Source intelligence:** Project-Harvester- and SssssssskiLLL.
- **Bounded specialist research:** CORE-ON, with independent editorial and evidence controls.

## 5. Classification rules

Every capability must have one primary domain, zero or more secondary tags, one accountable owner, one authoritative repository, a maturity state and an interface contract if it crosses boundaries. Do not create two canonical owners for one dataset or executable responsibility. Cross-domain references are allowed; uncontrolled data replication is not.

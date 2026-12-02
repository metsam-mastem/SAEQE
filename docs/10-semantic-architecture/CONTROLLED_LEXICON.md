# Controlled Semantic Lexicon

**Document ID:** SAEQE-DOC-LEX-0001  
**Version:** 0.1.0  
**Status:** BASELINE PROPOSAL — owner-directed  
**Language policy:** Persian concept + stable Latin transliteration + precise English engineering gloss.

## 1. Naming doctrine

Use the Persian conceptual vocabulary as the shared mental model. Use the Latin form as the stable repository, identifier and interface token. Use the English gloss to disambiguate technical meaning. A metaphor may name a system, product family or architectural pattern; it must not replace the functional name of an API, schema, security control, test or executable component.

## 2. Canonical vocabulary

| Persian | Canonical token | Engineering meaning | Boundary |
|---|---|---|---|
| جریان | JARYAN / Flow | End-to-end flow orchestration: work, state, events and transitions | Flow is not a data store |
| ریسمان | RISMAN / Threadline | A persistent semantic or operational linkage between records, tasks or systems | One linkage, not a bundle |
| نخ | NAKH / Thread | The smallest traceable line of continuity or relation | Atomic relation; not an entire workflow |
| مدار | MADAR / Circuit | A bounded, executable or traversable arrangement of components and interfaces | Has defined entry, exit, state and boundary |
| قطره | QATRE / Drop | An atomic knowledge/evidence item with provenance and epistemic status | Cannot be treated as verified fact by default |
| کلاف | KOLAF / Skein | A named bundle of related threads, drops and references | A curated bundle, not a database |
| زنجیره | ZANJIREH / Chain | Ordered dependency, event, evidence or transformation sequence | Order and predecessor/successor matter |
| مخزن | MAKHZAN / Repository or Vault | Governed durable storage boundary and source of truth | Ownership, access, retention and lifecycle required |
| منبع | MANBA / Source | Origin from which a claim, datum or artefact is derived | Source is not the derived record |
| کاوک | KAAVAAK / Scout | Small explorer for reconnaissance, discovery and source finding | Discovery does not equal validation |
| شید | SHEED / Sunlight and Radiance | Illumination: explanation, visualisation, interpretation and insight | Makes information legible; does not change its evidence status |
| صاعقه | SAEQE / Lightning | Rapid signal, retrieval, recall, event response and continuity identity | Performance metaphor, not a latency guarantee |

## 3. Distinctions that must remain explicit

- **نخ (NAKH)** is one atomic relation; **ریسمان (RISMAN)** is a durable linkage or continuity thread across contexts.
- **کلاف (KOLAF)** groups multiple threads and drops; **زنجیره (ZANJIREH)** orders them causally or temporally.
- **مدار (MADAR)** describes a bounded topology or execution route; **جریان (JARYAN)** describes movement and orchestration through time.
- **منبع (MANBA)** is the origin; **قطره (QATRE)** is the captured, typed item derived from that origin; **مخزن (MAKHZAN)** is where governed items are held.
- **کاوک (KAAVAAK)** discovers candidates; validation and acceptance are separate controlled activities.
- **شید (SHEED)** explains or renders; it cannot upgrade UNKNOWN to CONFIRMED.
- **SAEQE** may optimise recall and response, but no real-time or performance claim is valid without measured evidence.

## 4. Brand and system semantics

### SAEQE — Lightning / صاعقه
The unifying platform identity. Its semantic field is fast signal, recall, memory continuity, event response and the ability to retrieve governed knowledge from its repositories. The platform remains the control and integration boundary; lightning characters and visual identity are presentation semantics, not service names.

### JARYAN — Flow / جریان
The flow and orchestration concept: moving a work item through intake, interpretation, decision, execution, verification and learning. The memory-referenced JARYAN Universal Workbench remains a separate project stream; its current canonical repository is UNVERIFIED in this connected inventory. Do not equate empty JRYAN repositories with that project.

### KAAVAAK — Scout / کاوک
The explorer concept. The existing KAAVAAK repository is the aviation/aerospace knowledge atlas and specialist source registry. Its scouting function is discovery and structured intake, not a replacement for EKTA or SAEQE.

### SHEED — Sunlight and Radiance / شید
The sunlight/radiance concept: dashboards, explainers, visual projections, maps, observability and insight surfaces that make hidden structure legible. The SHEED repository now contains a merged documentation foundation; the visualisation/runtime implementation remains NOT_IMPLEMENTED.

### HAA-D-3 and HAD3 — Accident / Incident
The owner-directed semantic association is accident and incident learning: event capture, causal analysis, hazard pathways, evidence chains, corrective actions and recurrence prevention. Preserve the existing repository slug HAA-D-3. HAD3 is a reserved spelling/alias, not a verified second repository. The exact acronym expansion and relationship between spellings remain UNKNOWN. The older “Neural Odyssey” description is legacy metadata to reconcile, not a silently discarded historical fact.

## 5. Technical identifier rule

Use functional names in source code and contracts, e.g. `memory-record`, `source-record`, `evidence-link`, `workflow-run`, `incident-case`, `repository-manifest`. Use the semantic token as a namespace, product identity or documented architectural pattern only when its meaning is registered here.

## 6. Change control

New terms require a unique token, definition, scope, non-equivalences, owner, status, examples and migration impact. Do not introduce synonyms for existing controlled terms without an explicit deprecation/mapping record.

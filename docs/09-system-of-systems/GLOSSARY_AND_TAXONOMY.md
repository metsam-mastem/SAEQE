# Glossary and Controlled Taxonomy

**Document ID:** SAEQE-DOC-GLO-0001  
**Version:** 0.1.0  
**Status:** APPROVED FOR BASELINE DEVELOPMENT — 2026-12-02

## 1. Terminology principles
Use one canonical term per concept. Record synonyms as aliases, not competing definitions. Define Persian and English terms together where useful. Preserve standard names and acronyms exactly. A term definition must not imply that a capability exists.

## 2. Core glossary
| Canonical term | فارسی | Definition |
|---|---|---|
| Portfolio | سبد دارایی‌ها | Collection of projects, systems, products and supporting assets under common strategy or ownership. |
| System-of-Systems (SoS) | سامانه سامانه‌ها | Independently managed constituent systems collaborating to deliver capabilities unavailable from one system alone. |
| Constituent System | سامانه عضو | Independently governed system participating in the SoS. |
| System Boundary | مرز سامانه | Declared limits of responsibility, control, data and interfaces. |
| Segment | بخش | Major functional grouping within a system. |
| Subsystem | زیرسامانه | Bounded part with defined responsibilities and interfaces. |
| Configuration Item | قلم پیکربندی | Item placed under configuration identification and change control. |
| Capability | قابلیت | Ability to achieve a measurable outcome under stated conditions. |
| Interface | رابط | Defined boundary through which systems exchange information or services. |
| Interface Control Document | سند کنترل رابط | Controlled document defining interface characteristics and responsibilities. |
| Mission | مأموریت | Bounded work unit with intent, constraints, owner, plan, status and evidence. |
| Requirement | الزام | Testable statement of a necessary capability, behavior or constraint. |
| Verification | صحه‌گذاری انطباق | Objective evidence that specified requirements are met. |
| Validation | اعتبارسنجی نیاز | Evidence that the resulting system satisfies intended use and stakeholder needs. |
| Traceability | ردیابی‌پذیری | Ability to follow relationships among needs, requirements, design, implementation, tests and releases. |
| Provenance | منشأ | Origin and transformation history of information or an artifact. |
| Baseline | خط مبنا | Approved, controlled reference configuration used for comparison and change control. |
| Tailoring | بومی‌سازی کنترل‌شده | Deliberate selection, adaptation or exclusion of practices with rationale. |
| Technical Publication | انتشارات فنی | Controlled information supporting operation, maintenance, training or engineering. |
| Data Module | ماژول داده | Self-contained identified technical information unit; S1000D defines a formal model. |
| Capability Registry | رجیستری قابلیت | Catalog of capabilities, owners, contracts, versions and lifecycle status. |
| Federated Knowledge | دانش فدرال | Searchable knowledge whose authoritative records remain under separate owners. |
| Change Impact Analysis | تحلیل اثر تغییر | Identification of affected requirements, interfaces, consumers, tests and releases. |

## 3. Controlled status vocabulary
Epistemic: CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED, SUPERSEDED.  
Lifecycle: DRAFT, IN_REVIEW, APPROVED, RELEASED, RETIRED.  
Verification: PASS, FAIL, NOT_RUN, BLOCKED, INCONCLUSIVE.

Never combine these dimensions into one ambiguous status field.

## 4. Domain codes
SYS system/SoS; INT integration/interfaces; GOV governance; ID identity/access; DATA data; KNW knowledge/provenance; AI AI/agents; SW software; HW hardware; SEC security/privacy; OPS operations; TST testing/assurance; UX user experience; COM commercial/product.

New codes require a controlled dictionary update.

## 5. Classification dimensions
Classify records by domain, system level, artifact type, lifecycle, epistemic status, sensitivity and source class (normative, official guidance, academic, implementation, community or internal).

## 6. Term change control
A term change records old and new canonical terms, rationale, affected files/IDs, aliases retained, migration plan and approval. Do not silently rewrite historical records.

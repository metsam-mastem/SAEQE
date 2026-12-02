# Standards Applicability and Tailoring Matrix

**Document ID:** SAEQE-DOC-STD-0002  
**Version:** 0.1.0  
**Status:** APPROVED AS INTERNAL REFERENCE BASELINE — 2026-12-02

## 1. Policy
Use standards as authoritative requirements only when scope, jurisdiction, product class and contractual applicability are established. Otherwise, treat them as guidance and record the tailoring rationale. Verify the current edition and obtain licensed copies where required; public summaries are not substitutes for normative text.

## 2. Reference matrix
| Reference | Subject | Application | Applicability |
|---|---|---|---|
| NASA NPR 7123.1D | NASA systems-engineering processes | Lifecycle processes, requirements, reviews and technical management | Tailored guidance; NASA internal directive, not binding on SAEQE |
| NASA Systems Engineering Handbook | Systems-engineering practice | Architecture, decomposition, verification, validation, risk and configuration | Primary guidance |
| ISO/IEC/IEEE 15288 | System life-cycle processes | System and SoS lifecycle framework | Candidate normative framework; edition/license to verify |
| ISO/IEC/IEEE 12207 | Software life-cycle processes | Software development and maintenance | Candidate normative framework |
| ISO/IEC/IEEE 29148 | Requirements engineering | Requirement quality and traceability | Candidate normative framework |
| ISO/IEC/IEEE 42010 | Architecture description | Architecture concerns, viewpoints and views | Candidate normative framework |
| ISO/IEC/IEEE 15289 | Life-cycle information items | Documentation planning and information products | Candidate normative framework |
| SAE AS9100D | Aerospace quality management | Quality, configuration, supplier and risk discipline | Guidance unless aerospace QMS scope is formally adopted |
| ASD S1000D | Technical publications | Modular, reusable, controlled technical information | Adapt information modularity; no S1000D compliance claim |
| EASA Part-21 | Aircraft design/production approval | Only if a constituent develops or supports regulated aeronautical products | Not applicable to general software by default |
| EASA Part-IS | Aviation information security | Where aviation regulatory scope or contractual flow-down applies | Conditional |
| ICAO Annex 19 / Doc 9859 | Safety management | Safety-risk concepts for relevant aviation operations | Conditional guidance |
| NIST SSDF | Secure software development | Secure development practices and evidence | Applicable guidance |
| OWASP ASVS / SAMM | Application security | Web/API security controls and maturity | Applicable guidance |
| Clean Code / language style guides | Maintainable source code | Naming, cohesion, simplicity, testability and reviewability | Engineering practice, not certification |

## 3. AS9100 and S1000D clarification
The term AST100 is not sufficiently identified as a standard number. The likely intended reference may be AS9100, the aerospace quality-management-system standard. S1000D is a separate and materially different specification for technical publications using structured information modules. Both are distinct references; neither is assumed mandatory.

## 4. Tailoring record
For each adopted practice record: reference and edition; adopted requirement/practice; system/domain; disposition ADOPT, ADAPT, DEFER or NOT APPLICABLE; rationale and risk; evidence required; owner and review date.

Do not copy copyrighted standards into the repository. Store bibliographic metadata, permitted excerpts only where licensed, implementation notes and traceability to the official publisher.

## 5. Regulatory applicability gate
Before claiming aviation regulatory applicability identify product classification, intended operational environment, jurisdiction and competent authority, customer/contractual flow-down, safety classification, required approvals and conformity assessment. Until then use the phrase “informed by selected aerospace systems-engineering practices,” not “EASA/ICAO/NASA compliant.”

## 6. Primary references
- NASA NPR 7123.1D: https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_
- NASA Systems Engineering Handbook: https://www.nasa.gov/reference/systems-engineering-handbook/
- NASA Technical Standards: https://standards.nasa.gov/
- SAE AS9100: https://www.sae.org/standards/content/as9100/
- ASD S1000D: https://s1000d.org/
- EASA Easy Access Rules: https://www.easa.europa.eu/en/document-library/easy-access-rules
- ICAO Safety Management: https://www.icao.int/safety/SafetyManagement
- ISO standards catalogue: https://www.iso.org/standards.html
- NIST SSDF: https://csrc.nist.gov/pubs/sp/800/218/final
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/

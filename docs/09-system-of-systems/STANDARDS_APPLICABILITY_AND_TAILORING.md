# Standards Applicability and Tailoring Matrix

**Document ID:** SAEQE-DOC-STD-0002  
**Version:** 0.1.1  
**Status:** APPROVED AS INTERNAL REFERENCE BASELINE — 2026-12-02

## 1. Policy
Use a standard as a binding requirement only when its scope, jurisdiction, product class, contract and edition are established. Otherwise, use it as guidance and record the tailoring rationale. Verify the current edition and obtain licensed copies where required. A public summary is not a substitute for normative text.

## 2. Resolve the ambiguous reference AST100
AST100 is not a sufficiently precise identifier. It may refer to one of several different aviation documentation/quality references:

- **ATA Spec 100:** legacy manufacturers' technical-data and technical-publication format. ATA states that Spec 100 and Spec 2100 were incorporated into ATA iSpec 2200 in 2000 and are no longer updated.
- **ATA iSpec 2200:** Information Standards for Aviation Maintenance. It addresses the content, structure and electronic exchange of aircraft engineering and maintenance information, including the ATA Standard Numbering System.
- **ASD-STE100:** Simplified Technical English, a controlled-language standard for technical documentation. Issue 9 was published on 2025-01-15.
- **AS9100:** Aerospace Quality Management System requirements. This concerns organizational quality management, not technical writing or aircraft chapter numbering.

Do not use AST100 as a canonical standard name. Record the exact intended reference in each standards register entry.

## 3. Reference matrix

| Reference | Subject | Application to SAEQE SoS | Applicability |
|---|---|---|---|
| NASA NPR 7123.1D | NASA systems-engineering processes and requirements | Lifecycle, requirements, technical management, reviews and evidence | Tailored guidance; NASA internal directive, not binding on SAEQE |
| NASA Systems Engineering Handbook | Systems-engineering practice | Architecture, decomposition, verification, validation, risk and configuration | Primary guidance |
| ISO/IEC/IEEE 15288 | System life-cycle processes | System and SoS lifecycle framework | Candidate normative framework; edition/license to verify |
| ISO/IEC/IEEE 12207 | Software life-cycle processes | Software development and maintenance | Candidate normative framework |
| ISO/IEC/IEEE 29148 | Requirements engineering | Requirement quality, traceability and management | Candidate normative framework |
| ISO/IEC/IEEE 42010 | Architecture description | Architecture concerns, viewpoints and views | Candidate normative framework |
| ISO/IEC/IEEE 15289 | Life-cycle information items | Documentation planning and information products | Candidate normative framework |
| SAE AS9100D | Aerospace quality management | Quality, configuration, supplier and risk discipline | Guidance unless aerospace QMS scope is formally adopted |
| ASD S1000D | Technical publications using common source data | Modular, reusable, controlled technical information and applicability | Adapt selected information-management principles; no compliance claim |
| ATA iSpec 2200 | Aviation maintenance information standards | Technical information structure, exchange and ATA system numbering | Domain reference; use only for aviation-specific records where applicable |
| ATA Spec 1000BR | Civil aviation business rules for S1000D | Aviation-specific S1000D implementation rules | Conditional; use only with the applicable S1000D project baseline |
| ASD-STE100 Issue 9 | Controlled technical English | Clear, consistent English technical procedures and maintenance-style writing | Apply to relevant English technical publications; not a universal language rule |
| EASA Part-21 | Aircraft/related-product design and production approval | Only if a constituent develops or supports regulated aeronautical products | Not applicable to general software by default |
| EASA Part-IS | Aviation information-security management | Where aviation regulatory scope or contractual flow-down applies | Conditional |
| ICAO Annex 19 | Safety management provisions | Safety-management framework for relevant aviation operations | Conditional |
| ICAO Doc 9859 | Safety Management Manual | SMS/SSP implementation guidance | Conditional guidance |
| ICAO Doc 10159 | Safety Intelligence Manual | Safety data collection, processing, analysis and information exchange | Conditional guidance for safety-data systems |
| NIST SSDF | Secure software development | Secure development practices and evidence | Applicable guidance |
| OWASP ASVS / SAMM | Application security | Web/API security controls and maturity | Applicable guidance |
| Clean Code / language style guides | Maintainable source code | Naming, cohesion, simplicity, testability and reviewability | Engineering practice, not certification |

## 4. Tailoring record
For each adopted practice record:
- Reference, exact edition/issue and publisher.
- Requirement or practice being adopted.
- System/domain where it applies.
- Disposition: ADOPT, ADAPT, DEFER or NOT APPLICABLE.
- Rationale, risk and evidence required.
- Responsible owner and review date.
- Contract/customer flow-down, if any.

Do not copy copyrighted standards into the repository. Store bibliographic metadata, permitted excerpts only where licensed, implementation notes and traceability to the official publisher.

## 5. Technical-writing policy
Use controlled terminology and one canonical term per concept. Use short, direct, testable statements for requirements. Use numbered procedural steps, prerequisites, warnings, cautions and expected results where relevant. For English maintenance-style procedures within scope, evaluate ASD-STE100 Issue 9. Do not claim STE conformity for Persian text; create a separately governed Persian technical-writing guide and glossary. S1000D and ATA iSpec 2200 are not interchangeable with a general-purpose style guide.

## 6. Regulatory applicability gate
Before claiming aviation regulatory applicability identify:
1. Product or service classification.
2. Intended operational environment.
3. Jurisdiction and competent authority.
4. Customer/contractual flow-down.
5. Safety classification and assurance level, where relevant.
6. Required approvals and conformity assessment.

Until this assessment is complete, use “informed by selected aerospace systems-engineering practices,” not “EASA/ICAO/NASA compliant.”

## 7. Primary references
- NASA NPR 7123.1D: https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_
- NASA Systems Engineering Handbook: https://www.nasa.gov/reference/systems-engineering-handbook/
- NASA Technical Standards: https://standards.nasa.gov/
- SAE AS9100: https://www.sae.org/standards/content/as9100/
- S1000D Council: https://public.s1000d.org/
- ATA e-Business standards: https://ataebiz.org/standards/
- ASD-STE100 official site: https://www.asd-ste100.org/
- EASA Easy Access Rules: https://www.easa.europa.eu/en/document-library/easy-access-rules
- ICAO Safety Management Manual: https://www.icao.int/safety-management/SMI/SMM
- ICAO Safety Intelligence Manual guidance: https://www.icao.int/safety-management/guidance-material
- ISO standards catalogue: https://www.iso.org/standards.html
- NIST SSDF SP 800-218: https://csrc.nist.gov/pubs/sp/800/218/final
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/

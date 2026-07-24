<div align="center">

# Cryptography Calendar Report

**Standards, policy, ecosystem changes, and migration deadlines**

Current through **July 24, 2026** | [Subscribe](calendar.ics) | [YAML source](data/events.yaml)

</div>

> Generated file. Edit <code>data/events.yaml</code> and run <code>python scripts/generate_report.py</code>.

## At a glance

| Tracked events | Future milestones | Critical future dates | Source domains |
| ---: | ---: | ---: | ---: |
| **26** | **17** | **8** | **8** |

## Action horizon

Events in the next 12 months from the source review date.

| Date | Priority | Event | Required attention |
| --- | --- | --- | --- |
| Sep 7, 2026 | **Critical** | **OpenSSL 3.0 LTS reaches end of support**<br>[OpenSSL](https://www.openssl-library.org/policies/releasestrat/), [OpenSSL](https://openssl-library.org/roadmap/), [OpenSSL](https://www.openssl-library.org/source/) | Plan migration to a supported OpenSSL line, especially for FIPS deployments tied to OpenSSL 3.0. |
| Sep 15, 2026 | **High** | **CA/B Forum sunsets remaining SHA-1 in certificates and CRLs**<br>[CA/B Forum requirements](https://raw.githubusercontent.com/cabforum/servercert/main/docs/BR.md) | Inventory CA and CRL signing paths for residual SHA-1 use and remove before the compliance date. |
| Sep 21, 2026 | **Critical** | **FIPS 140-2 validations move from active to historical status**<br>[NIST CSRC](https://csrc.nist.gov/Projects/Cryptographic-Module-Validation-Program), [NIST CSRC](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/FAQs) | Move new systems and procurement planning to FIPS 140-3 validated modules. |
| Oct 22, 2026 | **High** | **OpenSSL 3.4 reaches end of support**<br>[OpenSSL](https://www.openssl-library.org/policies/releasestrat/) | Avoid deploying new dependencies on OpenSSL 3.4 unless an upgrade path is already scheduled. |
| Nov 1, 2026 | **High** | **OpenSSL 3.6 reaches end of support**<br>[OpenSSL](https://www.openssl-library.org/policies/releasestrat/) | Prefer OpenSSL 3.5 LTS or later support windows for longer-lived deployments. |
| Dec 19, 2026 (calculated) | **High** | **EO 14412 deadline for proposed FAR PQC contractor rule**<br>[White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Watch for FAR rulemaking and prepare contractor cryptography inventories and migration plans. |
| 2027 (expected) | **Medium** | **NIST expects final HQC PQC standard in 2027**<br>[NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) | Track NIST PQC publications for HQC draft and final standard dates. |
| Mar 15, 2027 | **Critical** | **Public TLS certificate maximum validity drops to 100 days**<br>[CA/B Forum requirements](https://raw.githubusercontent.com/cabforum/servercert/main/docs/BR.md) | Ensure renewal automation, failure alerts, and validation refresh workflows are ready for 100-day certificates. |
| Mar 19, 2027 (calculated) | **High** | **EO 14412 deadline for CISA/NIST cryptographic bill of materials guidance**<br>[White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Prepare to align cryptographic inventory formats with forthcoming CBOM guidance. |
| May 14, 2027 | **High** | **OpenSSL 4.0 reaches end of support**<br>[OpenSSL](https://www.openssl-library.org/policies/releasestrat/) | Track OpenSSL 4.x/5.x migration plans if adopting the 4.0 major line. |

## Complete timeline

### 2024

| Date | Event | Scope | Status |
| --- | --- | --- | --- |
| Aug 13, 2024 | **NIST finalizes first three PQC FIPS standards**<br>NIST approved FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA), establishing the initial finalized PQC standards for key establishment and digital signatures.<br>*Action:* Begin or continue migration planning around ML-KEM, ML-DSA, and SLH-DSA where appropriate.<br>*Sources:* [NIST CSRC](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved), [NIST](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards) | Post Quantum Cryptography, Standards<br>Global | Past<br>**High** |
| Dec 4, 2024 | **Comments due on NIST SP 800-131A Rev. 3 initial public draft**<br>The initial public draft proposed updated transition guidance, including retirement schedules for ECB confidentiality use, DSA signature generation, SHA-1, and 224-bit hash functions.<br>*Action:* Track final publication and update affected algorithm transition plans when NIST finalizes the revision.<br>*Sources:* [NIST CSRC](https://csrc.nist.gov/pubs/sp/800/131/a/r3/ipd) | Standards, Algorithm Transition<br>U.S. | Past<br>**Medium** |

### 2025

| Date | Event | Scope | Status |
| --- | --- | --- | --- |
| Mar 11, 2025 | **NIST selects HQC as additional PQC KEM for standardization**<br>NIST selected HQC as a backup key-encapsulation mechanism to ML-KEM and said a finalized standard is expected in 2027 after draft publication and comment.<br>*Action:* Watch for the HQC draft standard and public comment window.<br>*Sources:* [NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption), [NIST](https://www.nist.gov/news-events/news/2025/03/nist-pqc-standardization-process-hqc-announced-4th-round-selection) | Post Quantum Cryptography, Standards<br>Global | Past<br>**Medium** |
| May 16, 2025 | **CA/B Forum SC-081 certificate lifetime reduction ballot effective**<br>SC-081 introduced the staged reduction of public TLS certificate maximum validity and validation data reuse periods from 2026 through 2029.<br>*Action:* Ensure certificate automation and validation workflows are ready for the staged March deadlines.<br>*Sources:* [CA/B Forum](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/), [CA/B Forum requirements](https://raw.githubusercontent.com/cabforum/servercert/main/docs/BR.md) | Web PKI, Compliance, Algorithm Transition<br>Web PKI | Past<br>**High** |
| Aug 13, 2025 | **NIST publishes SP 800-232 Ascon lightweight cryptography standard**<br>NIST published SP 800-232, standardizing Ascon-AEAD128, Ascon-Hash256, Ascon-XOF128, and Ascon-CXOF128 for constrained devices.<br>*Action:* Evaluate Ascon where resource constraints make conventional cryptographic standards difficult to deploy.<br>*Sources:* [NIST CSRC](https://csrc.nist.gov/Projects/lightweight-cryptography), [NIST](https://www.nist.gov/news-events/news/2025/08/nist-finalizes-lightweight-cryptography-standard-protect-small-devices) | Lightweight Cryptography, Standards<br>Global | Past<br>**Medium** |

### 2026

| Date | Event | Scope | Status |
| --- | --- | --- | --- |
| Feb 5, 2026 | **Chrome Root Program Policy version 1.8 published**<br>Chrome Root Program Policy 1.8 updated requirements and expectations for CAs, including automation support and certificate transparency expectations.<br>*Action:* Review policy changes if operating or depending on a Chrome-trusted CA hierarchy.<br>*Sources:* [Chrome Root Program](https://googlechrome.github.io/chromerootprogram/) | Web PKI, Compliance<br>Web PKI | Past<br>**Medium** |
| Mar 15, 2026 | **Public TLS certificate maximum validity drops to 200 days**<br>Under the CA/B Forum TLS Baseline Requirements, Subscriber Certificates issued on or after this date and before 2027-03-15 must not exceed 200 days of validity; domain and IP validation data reuse drops to 200 days.<br>*Action:* Verify certificate issuance, renewal, monitoring, and validation reuse automation handles 200-day certificates.<br>*Sources:* [CA/B Forum requirements](https://raw.githubusercontent.com/cabforum/servercert/main/docs/BR.md) | Web PKI, Compliance<br>Web PKI | Past<br>**Critical** |
| Jun 15, 2026 | **Chrome requires CT logging of TLS precertificates before certificate issuance**<br>Chrome Root Program Policy states that effective this date, relevant CA Owners must ensure TLS server authentication precertificates are logged to at least one Chrome-recognized usable or qualified CT log before issuing the corresponding certificate.<br>*Action:* Confirm CA issuance pipelines enforce CT logging before final certificate issuance.<br>*Sources:* [Chrome Root Program](https://googlechrome.github.io/chromerootprogram/) | Web PKI, Compliance<br>Web PKI | Past<br>**High** |
| Jun 22, 2026 | **U.S. Executive Order 14412 on advanced cryptographic attacks signed**<br>EO 14412 directs accelerated U.S. federal migration to NIST-approved PQC and support for critical infrastructure transitions.<br>*Action:* Use the order as the anchor date for the 2026-2027 planning, guidance, and procurement deadlines.<br>*Sources:* [White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/), [White House](https://www.whitehouse.gov/fact-sheets/2026/06/fact-sheet-president-donald-j-trump-secures-the-nation-against-advanced-cryptographic-attacks/) | Post Quantum Cryptography, Compliance<br>U.S. | Past<br>**High** |
| Sep 7, 2026 | **OpenSSL 3.0 LTS reaches end of support**<br>OpenSSL 3.0 LTS is supported until 2026-09-07; after that date the upstream project no longer provides fixes for the 3.0 line.<br>*Action:* Plan migration to a supported OpenSSL line, especially for FIPS deployments tied to OpenSSL 3.0.<br>*Sources:* [OpenSSL](https://www.openssl-library.org/policies/releasestrat/), [OpenSSL](https://openssl-library.org/roadmap/), [OpenSSL](https://www.openssl-library.org/source/) | Library Lifecycle, Compliance<br>Global | Upcoming<br>**Critical** |
| Sep 15, 2026 | **CA/B Forum sunsets remaining SHA-1 in certificates and CRLs**<br>The TLS Baseline Requirements list 2026-09-15 as the compliance date to sunset all remaining use of SHA-1 in Certificates and CRLs.<br>*Action:* Inventory CA and CRL signing paths for residual SHA-1 use and remove before the compliance date.<br>*Sources:* [CA/B Forum requirements](https://raw.githubusercontent.com/cabforum/servercert/main/docs/BR.md) | Web PKI, Algorithm Transition, Compliance<br>Web PKI | Upcoming<br>**High** |
| Sep 21, 2026 | **FIPS 140-2 validations move from active to historical status**<br>CMVP says FIPS 140-2 modules remain on the active list through 2026-09-21; on 2026-09-22 only FIPS 140-3 validations remain active.<br>*Action:* Move new systems and procurement planning to FIPS 140-3 validated modules.<br>*Sources:* [NIST CSRC](https://csrc.nist.gov/Projects/Cryptographic-Module-Validation-Program), [NIST CSRC](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/FAQs) | Compliance, Algorithm Transition<br>U.S. | Upcoming<br>**Critical** |
| Oct 22, 2026 | **OpenSSL 3.4 reaches end of support**<br>OpenSSL release policy lists OpenSSL 3.4 support through 2026-10-22.<br>*Action:* Avoid deploying new dependencies on OpenSSL 3.4 unless an upgrade path is already scheduled.<br>*Sources:* [OpenSSL](https://www.openssl-library.org/policies/releasestrat/) | Library Lifecycle<br>Global | Upcoming<br>**High** |
| Nov 1, 2026 | **OpenSSL 3.6 reaches end of support**<br>OpenSSL release policy lists OpenSSL 3.6 support through 2026-11-01.<br>*Action:* Prefer OpenSSL 3.5 LTS or later support windows for longer-lived deployments.<br>*Sources:* [OpenSSL](https://www.openssl-library.org/policies/releasestrat/) | Library Lifecycle<br>Global | Upcoming<br>**High** |
| Dec 19, 2026 (calculated) | **EO 14412 deadline for proposed FAR PQC contractor rule**<br>EO 14412 directs the FAR Council, within 180 days of 2026-06-22, to publish a proposed rule requiring covered contractors to comply by 2030-12-31 with NIST FIPS, including applicable PQC FIPS.<br>*Action:* Watch for FAR rulemaking and prepare contractor cryptography inventories and migration plans.<br>*Sources:* [White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Post Quantum Cryptography, Compliance<br>U.S. | Upcoming<br>**High** |

### 2027

| Date | Event | Scope | Status |
| --- | --- | --- | --- |
| 2027 (expected) | **NIST expects final HQC PQC standard in 2027**<br>NIST stated that the HQC standard is expected to be finalized in 2027 after a draft and public comment period.<br>*Action:* Track NIST PQC publications for HQC draft and final standard dates.<br>*Sources:* [NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) | Post Quantum Cryptography, Standards<br>Global | Tentative<br>**Medium** |
| Mar 15, 2027 | **Public TLS certificate maximum validity drops to 100 days**<br>Under the CA/B Forum TLS Baseline Requirements, Subscriber Certificates issued on or after this date and before 2029-03-15 must not exceed 100 days of validity; domain and IP validation data reuse drops to 100 days.<br>*Action:* Ensure renewal automation, failure alerts, and validation refresh workflows are ready for 100-day certificates.<br>*Sources:* [CA/B Forum requirements](https://raw.githubusercontent.com/cabforum/servercert/main/docs/BR.md) | Web PKI, Compliance<br>Web PKI | Upcoming<br>**Critical** |
| Mar 19, 2027 (calculated) | **EO 14412 deadline for CISA/NIST cryptographic bill of materials guidance**<br>EO 14412 directs CISA, coordinated with NIST, within 270 days of 2026-06-22, to release public guidance describing minimum elements for a cryptographic bill of materials.<br>*Action:* Prepare to align cryptographic inventory formats with forthcoming CBOM guidance.<br>*Sources:* [White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Post Quantum Cryptography, Compliance<br>U.S. | Upcoming<br>**High** |
| May 14, 2027 | **OpenSSL 4.0 reaches end of support**<br>OpenSSL release policy lists OpenSSL 4.0 support through 2027-05-14.<br>*Action:* Track OpenSSL 4.x/5.x migration plans if adopting the 4.0 major line.<br>*Sources:* [OpenSSL](https://www.openssl-library.org/policies/releasestrat/) | Library Lifecycle<br>Global | Upcoming<br>**High** |
| Dec 31, 2027 | **EO 14412 NIST PQC migration pilot completion deadline**<br>EO 14412 directs NIST to initiate a PQC migration pilot on an appropriate subset of NIST-owned or operated information systems and complete it no later than 2027-12-31.<br>*Action:* Use the pilot as a likely reference point for practical federal PQC migration patterns.<br>*Sources:* [White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Post Quantum Cryptography, Compliance<br>U.S. | Upcoming<br>**High** |

### 2029

| Date | Event | Scope | Status |
| --- | --- | --- | --- |
| Mar 15, 2029 | **Public TLS certificate maximum validity drops to 47 days**<br>Under the CA/B Forum TLS Baseline Requirements, Subscriber Certificates issued on or after this date must not exceed 47 days of validity; domain and IP validation data reuse drops to 10 days.<br>*Action:* Treat certificate automation, renewal observability, and issuance dependency resilience as mandatory operational capabilities.<br>*Sources:* [CA/B Forum requirements](https://raw.githubusercontent.com/cabforum/servercert/main/docs/BR.md) | Web PKI, Compliance<br>Web PKI | Upcoming<br>**Critical** |

### 2030

| Date | Event | Scope | Status |
| --- | --- | --- | --- |
| Apr 8, 2030 | **OpenSSL 3.5 LTS reaches end of support**<br>OpenSSL 3.5 is an LTS release supported until 2030-04-08.<br>*Action:* Use the support window in long-term platform and FIPS-provider planning.<br>*Sources:* [OpenSSL](https://www.openssl-library.org/policies/releasestrat/), [OpenSSL](https://openssl-library.org/roadmap/) | Library Lifecycle<br>Global | Upcoming<br>**High** |
| Dec 31, 2030 | **EO 14412 target for covered contractor compliance with PQC-relevant FIPS**<br>EO 14412 directs FAR Council rulemaking to require covered contractors to comply by this date with NIST FIPS, including applicable FIPS incorporating PQC compliant algorithms.<br>*Action:* Build procurement and product-readiness plans around PQC-capable, FIPS-aligned cryptography by end of 2030.<br>*Sources:* [White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Post Quantum Cryptography, Compliance<br>U.S. | Upcoming<br>**Critical** |
| Dec 31, 2030 | **EO 14412 deadline for HVA and high-impact PQC key establishment**<br>EO 14412 directs agencies to transition HVAs and high-impact systems to use PQC for key establishment by 2030-12-31.<br>*Action:* Prioritize cryptographic inventories, protocol upgrades, dependency readiness, and key-establishment migration for sensitive systems.<br>*Sources:* [White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Post Quantum Cryptography, Compliance<br>U.S. | Upcoming<br>**Critical** |
| Dec 31, 2030 | **NIST SHA-1 transition complete**<br>NIST plans to complete transition away from SHA-1 for applying cryptographic protection to all applications by 2030-12-31.<br>*Action:* Eliminate SHA-1 from cryptographic protection use cases well before the termination date, retaining only compatibility handling where guidance permits.<br>*Sources:* [NIST](https://www.nist.gov/news-events/news/2022/12/nist-transitioning-away-sha-1-all-applications) | Algorithm Transition, Standards<br>U.S. | Upcoming<br>**Critical** |

### 2031

| Date | Event | Scope | Status |
| --- | --- | --- | --- |
| Dec 31, 2031 | **EO 14412 deadline for HVA and high-impact PQC digital signatures**<br>EO 14412 directs agencies to transition HVAs and high-impact systems to use PQC for digital signatures by 2031-12-31.<br>*Action:* Plan signature-format, certificate, code-signing, document-signing, firmware, and identity-system migration paths.<br>*Sources:* [White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) | Post Quantum Cryptography, Compliance<br>U.S. | Upcoming<br>**Critical** |

## Coverage

| Category | Events | Definition |
| --- | ---: | --- |
| Compliance | 16 | Regulatory, federal, validation, procurement, or audit deadlines. |
| Post Quantum Cryptography | 10 | PQC algorithms, migration milestones, standards, and deployment guidance. |
| Web PKI | 7 | Publicly trusted TLS, CA/Browser Forum, certificate transparency, root programs, and certificate lifecycle requirements. |
| Standards | 6 | Formal standards, RFCs, FIPS, special publications, and standards-track drafts. |
| Algorithm Transition | 5 | Deprecations, withdrawals, key-length/hash/cipher migrations, and algorithm sunsets. |
| Library Lifecycle | 5 | Cryptographic library releases, support windows, and end-of-life dates. |
| Lightweight Cryptography | 1 | Cryptography for constrained devices, IoT, embedded, and low-resource systems. |

## Method

Every update includes a thorough sweep of primary regulatory, standards, and policy sources, including NIST/CSRC, CMVP/CAVP, IETF, CA/Browser Forum, browser root programs, OpenSSL, White House executive orders and fact sheets, the Federal Register, and relevant OMB, CISA, NSA, DHS, and DoD publications.

Approximate and calculated dates are explicitly labeled; source URLs and confidence remain in the YAML.

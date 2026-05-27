# Cryptography Calendar Watchlist

Dates and source claims that are relevant to the Cryptography & Security Lifecycle Calendar, but are not yet suitable for firm calendar treatment.

Use this file for:

- draft or proposed rules
- secondary-source claims that still need primary-source confirmation
- dates with only month, quarter, year, or range precision
- policy signals without enforcement mechanics
- vendor or standards activity worth rechecking

When an item becomes firm enough for the calendar, move it into `entries/` or `calendar.yaml` and leave a short note here if historical traceability is useful.

## Status values

| Status | Meaning |
|---|---|
| `watch` | Relevant, but not actionable enough for calendar entry. |
| `verify-source` | Needs primary-source confirmation. |
| `date-not-fixed` | Source gives a month, quarter, year, or range rather than a fixed date. |
| `draft-proposed` | Draft rule, draft standard, unsigned executive action, or open proposal. |
| `secondary-source-only` | Found in analyst/vendor/media summary, but not confirmed from the authority source. |
| `promoted` | Moved into calendar entry. |

## Items

### Microsoft CAPI/CSP registry workaround removal

- **Status:** promoted
- **Current handling:** calendar entry added at `entries/2026-04-14-microsoft-capi-csp-registry-workaround-removal.yaml`
- **Date precision:** April 2026 security update window; represented as 2026-04-14 using Patch Tuesday as the estimated operational date.
- **Source:** https://learn.microsoft.com/en-ca/answers/questions/5658071/capi-csp-deprecation-april-2026-clarification-need
- **Reason for prior watch status:** Microsoft Learn Q&A source gives an official Microsoft-hosted answer, but no exact day in April 2026.
- **Review note:** Recheck for a KB, Windows release health item, or product documentation page with an exact April 2026 update identifier.
- **Last reviewed:** 2026-05-27

### Draft U.S. executive order on PQC migration deadlines

- **Status:** draft-proposed
- **Claimed dates:** 2030-12-31 for key establishment; 2031-12-31 for digital signatures.
- **Source:** https://www.nextgov.com/cybersecurity/2026/05/draft-executive-order-would-set-deadlines-digital-signature-and-key-quantum-encryption/413668/
- **Reason not firm:** Reported as a draft executive order, not a signed order or final OMB/NIST/CISA directive.
- **Calendar treatment:** Add as T3 only if we want explicit monitoring of proposed federal deadlines. Promote to T1/T2 only after issuance or agency implementation guidance.
- **Last reviewed:** 2026-05-27

### Australia post-quantum cryptography transition target

- **Status:** verify-source
- **Claimed date:** end of 2030 for transition away from vulnerable asymmetric cryptography.
- **Source found:** https://postquantum.com/post-quantum/pqc-timeline-compression/
- **Needed source:** Australian Signals Directorate / Australian Cyber Security Centre official publication.
- **Reason not firm:** Current source is secondary.
- **Last reviewed:** 2026-05-27

### India PQC migration window

- **Status:** verify-source
- **Claimed window:** 2027-2029.
- **Source found:** https://postquantum.com/post-quantum/pqc-timeline-compression/
- **Needed source:** Government of India, CERT-In, MeitY, C-DAC, or other authoritative national cryptography migration source.
- **Reason not firm:** Current source is secondary and window-based.
- **Last reviewed:** 2026-05-27

### G7 financial-sector PQC roadmap

- **Status:** watch
- **Claimed window:** critical-system migration in the 2030-2032 range.
- **Source:** https://home.treasury.gov/system/files/136/G7-CEG-Quantum-Roadmap.pdf
- **Reason not firm:** The roadmap is not regulatory guidance or a supervisory expectation. Use as context for financial-sector planning, not as a deadline.
- **Last reviewed:** 2026-05-27

### AWS PQC rollout milestones

- **Status:** date-not-fixed
- **Claimed activity:** ML-KEM hybrid deployment and ML-DSA support across selected services.
- **Source:** https://aws.amazon.com/security/post-quantum-cryptography/
- **Reason not firm:** No dated enforcement, removal, mandatory customer migration, or default cutover found.
- **Last reviewed:** 2026-05-27

### SafeLogic cryptography compliance deadlines 2026-2027

- **Status:** verify-source
- **Source:** https://www.safelogic.com/blog/cryptography-compliance-deadlines-2026-2027
- **Reason not firm:** Source was not retrievable during review. Recheck later and trace any claims back to NIST, CMVP, PCI SSC, CA/B Forum, Microsoft, or another primary authority.
- **Last reviewed:** 2026-05-27

### CIQ three cryptographic deadlines 2026

- **Status:** verify-source
- **Source:** https://ciq.com/blog/three-cryptographic-deadlines-2026
- **Reason not firm:** Article body did not load reliably during review. Recheck later and trace claims to primary sources before adding calendar entries.
- **Last reviewed:** 2026-05-27

### PostQuantum.com PQC deadlines 2026-2030

- **Status:** verify-source
- **Source:** https://postquantum.com/pqc-migration-timelines/pqc-deadlines-2026-2030/
- **Reason not firm:** Direct fetch failed during review. Recheck later and trace any claims to official national, regulatory, standards, or vendor sources.
- **Last reviewed:** 2026-05-27

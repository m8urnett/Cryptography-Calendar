# Cryptography & Security Lifecycle Calendar — Scope

## Audience

This calendar is built for **CISOs, CTOs, CIOs, and security architects**. Entries must support decisions about budget, compliance attestation, architecture, vendor strategy, or program risk. Operational and engineering-level lifecycle events live in separate trackers.

## Inclusion Test

An event earns a calendar entry only if it meets **at least one** of the following:

1. **Hard regulatory deadline** — non-compliance creates legal, contractual, or audit exposure.
2. **Mandatory algorithm or protocol migration** — driven by a standards body, regulator, or dominant platform vendor (CA/B Forum, NIST, NSA, major browsers, hyperscalers).
3. **Architectural forcing function** — implementation requires multi-quarter program work, not a patch (e.g., FIPS module recertification, OpenSSL 4.0 provider model, PQC integration).
4. **Trust-anchor change** — affects browser root stores, OS trust stores, DNS root, or other ecosystem-wide trust posture.
5. **Cryptographic-control lifecycle event** — forces inventory, attestation, or migration of fielded systems (HSM firmware retirement, FIPS module sunsets, key-format deprecations).
6. **Strategic vendor lifecycle event with crypto consequences** — major-version transitions of crypto libraries, cloud KMS algorithm changes, sector-network sunsets.

## Out of Scope

The following are explicitly **excluded** from this calendar. Most belong in a separate platform/runtime tracker.

- Runtime and language EOLs (Node, Python, Java, .NET, Ruby) — unless the EOL directly retires a FIPS-validated configuration or named crypto provider.
- Patch-level library releases (OpenSSL 3.x.y minor versions, libsodium releases, etc.).
- Academic and research milestones without standards-body or vendor adoption.
- Consumer-only product crypto changes with no enterprise control surface (consumer messaging apps, consumer wallet ecosystems).
- Blockchain and digital-asset cryptography, unless the organization is a regulated custodian or issuer.
- Vendor-specific bug fixes, point releases, and configuration changes lacking ecosystem reach.

## Overlap Resolution

Many events touch multiple domains. To avoid double-listing or orphans, **assign each event to its primary domain by the source of authority driving the deadline**:

- Standards body deadline (NIST, ISO, IETF) → the matching standards section.
- Regulator deadline (EU, federal, sectoral) → §1.
- Browser or root-program policy → §5.
- Vendor-driven deadline → the relevant platform section (cloud, library, hardware).

If an event has both a regulatory deadline and a separate vendor implementation deadline, list both with cross-references.

## Priority Tiers

Tag each entry with a tier so readers can scan by severity:

- **T1 — Board-visible.** Regulatory deadlines, mandatory PQC migration phases, FIPS validation expirations, major trust-anchor changes.
- **T2 — Architecture-impacting.** Algorithm sunsets, protocol deprecations, library major versions, cloud KMS algorithm changes.
- **T3 — Monitor.** Standards drafts, comment-period closes, indicative roadmaps without firm enforcement dates.

---

# Domains

## 1. Regulatory & Compliance Cryptography Mandates

Cross-sector and sectoral regulations with cryptographic obligations and enforceable deadlines.

- **EU**: Cyber Resilience Act (CRA) main obligations and delegated acts, NIS2 cryptographic baselines, DORA ICT risk and encryption requirements, eIDAS 2 implementing acts (QWAC, EUDI Wallet crypto profiles).
- **US federal/sectoral**: HIPAA Security Rule encryption updates, GLBA Safeguards Rule, NYDFS Part 500, SEC cyber disclosure rules with crypto materiality, FTC Safeguards Rule.
- **PCI DSS** future-dated requirements (v4.x and successors) — covered here when the deadline is regulatory; cross-listed with §10.
- **ISO/IEC 27001 / 27002** transition deadlines for certified organizations.
- **National regulators**: OCC, FCA, MAS, APRA cryptographic supervisory guidance.

## 2. NIST & National Authority Cryptographic Guidance

Authoritative algorithm and key-management guidance that drives federal compliance and ripples through regulated industries.

- **SP 800-131A** algorithm transitions — approved, restricted, deprecated, disallowed designations.
- **SP 800-57 Part 1** key-management lifecycle and cryptoperiod updates.
- **SP 800-90 A/B/C** RNG, DRBG, and entropy source revisions.
- **SP 800-53 / 800-63 / 800-171 / 800-172** revision releases that change cryptographic control requirements.
- **NSA CNSA 2.0** component-level adoption deadlines (networking, OS, identity, software signing).
- **DoD PKI algorithm mandates** affecting cleared vendor ecosystems.
- **NIST lightweight cryptography** (Ascon family) entering federal profiles.

*Excluded:* tutorial-level publications and informational reports without compliance impact.

## 3. Post-Quantum Cryptography Migration

PQC has its own domain because it is the dominant cryptographic program for the next decade and crosses every other layer.

- **FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA)** adoption milestones and successor standards.
- **NIST disallowed dates** for classical RSA, ECDSA, ECDH (IR 8547 and successors).
- **Hybrid → PQ-only** transition milestones in TLS, SSH, IPsec, S/MIME, code signing.
- **NSA CNSA 2.0 PQC milestones** by component category.
- **Cloud and OS PQC rollouts** with announced general-availability or default-enabled dates.
- **Sector-specific PQC mandates** (financial, defense, critical infrastructure).
- **Crypto-agility and inventory program triggers** — regulator or standards expectations that organizations have completed discovery.

## 4. Cryptographic Module Validation

FIPS and equivalent validation events that retire fielded modules or change validation regimes.

- **FIPS 140-2 → 140-3** transition closure (modules moving to historical).
- **FIPS 140-3 → 140-4** rollout, validation-program changes, entropy testing requirements.
- **HSM vendor firmware** validation transitions (Thales, Utimaco, Entrust, Marvell/Cavium, AWS CloudHSM, Azure Managed HSM, Google Cloud HSM).
- **Common Criteria** Protection Profile updates with cryptographic implications.

## 5. Public Trust Infrastructure

WebPKI and ecosystem trust changes driven by browsers, root programs, and the CA/B Forum.

- **CA/B Forum Baseline Requirements** updates affecting TLS, S/MIME, or code-signing certificate profiles.
- **TLS certificate lifetime reductions** (200-day → 100-day → 47-day schedule).
- **Browser root store removals** by age, policy violation, or program exit.
- **Certificate Transparency** policy and log-program changes (SCT requirements, SCTNotAfter enforcement).
- **EKU and profile enforcement** changes by major browsers (e.g., clientAuth separation).
- **Root key rollovers** for major CAs with embedded-device impact.

## 6. Protocol Cryptography

IETF and equivalent protocol deprecations and mandates with deployment-wide impact.

- **TLS**: cipher-suite, key-exchange, and signature-algorithm deprecations; minimum-version enforcement.
- **SSH**: algorithm removal milestones (OpenSSH defaults, RSA/SHA-1, weak KEX, weak MACs).
- **IPsec / IKEv2**: AEAD-only transitions, legacy algorithm sunsets, VPN suite realignment.
- **DNSSEC**: root KSK rollovers, algorithm migrations (RSA → ECDSA / EdDSA).
- **Encrypted DNS**: DoH / DoT cipher and resolver-policy changes affecting enterprise visibility.
- **Wireless / EAP / WPA3**: enterprise Wi-Fi crypto profile updates.

## 7. Cloud Cryptographic Services

Hyperscaler decisions with multi-tenant blast radius for cryptographic posture.

- **AWS, Azure, GCP, Oracle Cloud** KMS / HSM algorithm additions, removals, and default changes.
- **Cloud PQC general-availability** dates and default-enabled milestones.
- **Cloud TLS enforcement** on customer-facing endpoints (minimum-version cutovers, cipher-suite restrictions).
- **API version deprecations** that break cryptographic configurations.
- **Cloud FIPS endpoint changes** (cross-listed with §4).

*Excluded:* feature-level releases without algorithm or trust impact.

## 8. Cryptographic Library Strategic Transitions

Major version transitions in libraries that drive enterprise rebuild, requalification, or FIPS realignment work.

- **OpenSSL major versions** and LTS branch EOL (3.0, 3.5, 4.0 architectural changes).
- **BoringSSL, LibreSSL, wolfSSL** strategic algorithm or API removals affecting downstream consumers.
- **JVM / .NET / Go crypto providers** removing or changing default algorithm support.
- **Windows CNG, Linux kernel crypto subsystem, macOS CryptoKit / Secure Enclave** changes that retire fielded configurations or shift FIPS posture.

*Excluded:* minor and patch releases. Inclusion test: does this force recompilation, recertification, or architectural review across the estate?

## 9. Identity, Email, and Code-Signing PKI

Non-WebPKI public-trust ecosystems with their own deadlines.

- **S/MIME Baseline Requirements** algorithm and profile transitions.
- **Code-signing Baseline Requirements** key-protection (HSM mandates), algorithm, and timestamping requirements.
- **DKIM / DMARC / ARC** algorithm deprecations (RSA-1024 retirement, SHA-1 removal).
- **Software supply-chain signing**: Sigstore / Cosign adoption mandates, package-registry signing (npm, PyPI, Maven Central, RubyGems, NuGet) when policy becomes enforced.
- **SBOM and attestation** signature format changes (in-toto, SLSA levels) where regulators or major customers require them.
- **PIV / CAC** algorithm transitions for organizations with federal-aligned identity programs.

## 10. Payments & Financial-Sector Cryptography

Payment ecosystem cryptographic deadlines distinct from general regulatory items in §1.

- **PCI DSS** future-dated cryptographic requirements (cross-listed with §1 when regulator-driven).
- **EMV** contact, contactless, mobile, and 3DS algorithm sunsets and protocol updates.
- **Card-network algorithm retirements** (3DES sunset, MAC algorithm transitions, tokenization profile updates) from Visa, Mastercard, American Express, Discover, UnionPay.
- **SWIFT CSP** baseline cryptographic updates and SWIFT PKI certificate-profile changes.
- **ANSI X9** standards changes: X9.24 key management, X9.143 / TR-31 key-block formats, X9.79 PKI, X9.82 RNG.
- **ISO 8583 / ISO 20022** message-security and key-management updates.
- **PSD2 / SCA** and equivalent strong-authentication regulatory updates affecting payment cryptography.

## 11. Hardware Root of Trust & Endpoint Cryptography

Hardware-anchored cryptography with deployment impact on managed estates. Narrow scope — most TPM and TEE changes do not earn calendar entries.

- **TPM 2.0** specification revisions that change PCR banks, hashing, or attestation formats.
- **TEE crypto changes** (Intel SGX / TDX, AMD SEV-SNP, ARM CCA, Apple Secure Enclave) when they break attestation, key wrap, or remote-attestation flows.
- **Secure Boot** signing-key transitions (Microsoft third-party UEFI CA rotation, equivalent OEM transitions).
- **FIDO2 / WebAuthn** attestation format changes and authenticator certification deadlines.
- **Mobile platform cryptography** (iOS, Android) only when changes break enterprise key-attestation, MDM crypto, or MFA flows.

*Excluded:* consumer mobile platform release notes without enterprise control-surface impact; SIM / eSIM / eUICC GSMA changes unless the organization operates carrier-grade infrastructure.

## 12. Long-Term Confidentiality & Records Cryptography

Events tied to long-horizon confidentiality, archival, and harvest-now-decrypt-later (HNDL) program planning.

- **HNDL inventory and migration milestones** flagged by regulators (financial, healthcare, defense) or audit frameworks.
- **ETSI long-term signature profile** changes (CAdES, PAdES, XAdES, ASiC) where regulators require updated formats.
- **Regulatory records-retention encryption** mandates with hard cutover dates.
- **Secure-deletion and crypto-erase** mandates affecting end-of-life and decommissioning programs.

---

# Calendar Hygiene

- **One canonical entry per event.** Cross-reference from secondary domains, never duplicate.
- **Each entry includes:** date, title, tier, primary domain, two-to-four-sentence operational-impact summary, authoritative reference URL, and (where applicable) the dependent control or program internal to the organization.
- **Estimated dates** must be tagged as such and re-validated quarterly.
- **Closed entries** (events that have passed) are retained for one calendar year then archived, except where the event continues to drive a program (e.g., FIPS 140-2 retirement remains visible during the 140-3 transition tail).
- **Sources of truth.** Each domain has a short list of primary references that are checked on a defined cadence (monthly for §5 and §6, quarterly for the rest, weekly for §3 during active PQC migration windows).

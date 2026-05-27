# Cryptography Calendar — Tag Taxonomy

Tagging dimensions for entries in the Cryptography & Security Lifecycle Calendar. These tags are **orthogonal to Domain (§1–§12) and Tier (T1–T3)** defined in `Topics.md` — they compose with those fields rather than overlapping them.

## How to use

- **Single-value** dimensions: pick exactly one.
- **Multi-value** dimensions: pick all that apply; if nothing fits, leave empty.
- Tags use lowercase-with-hyphens for grep-friendliness.
- Domain assignment still follows the "primary domain by source of authority" rule in `Topics.md`. Tags do not replace Domain.

---

## Dimension 1: Event Type (single-value)

What kind of event this is.

| Tag | Meaning |
|---|---|
| `deadline-regulatory` | Compliance or legal cutover |
| `deadline-enforcement` | Browser, root-program, or platform enforcement cutover |
| `deprecation` | Algorithm or protocol becomes non-compliant but not yet removed |
| `removal` | Algorithm, protocol, or trust anchor gone |
| `mandate-new` | New algorithm or profile becomes required |
| `eol-vendor` | Product, library, or runtime end-of-life |
| `validation-sunset` | FIPS or Common Criteria module retirement |
| `key-rollover` | Trust anchor key change |
| `lifetime-reduction` | Certificate or key validity period shortened |
| `standard-publish` | New standard or revision released |
| `comment-close` | Public comment period ends |
| `milestone-program` | Programmatic milestone (PQC GA, CNSA phase, etc.) |

## Dimension 2: Jurisdiction (single-value)

The legal or programmatic geography driving the deadline. Distinct from where affected systems live and distinct from country tags below.

`global` · `us-federal` · `us-dod` · `us-state` · `eu` · `uk` · `apac` · `sector-cross-border`

## Dimension 3: Country (multi-value)

Specific countries with material direct exposure, by ISO 3166-1 alpha-2 code. Use when readers need to slice by where their regulated operations sit. When Jurisdiction is `global`, leave Country empty unless a specific country adds compliance lift.

| Code | Country | Code | Country |
|---|---|---|---|
| `us` | United States | `jp` | Japan |
| `ca` | Canada | `kr` | South Korea |
| `uk` | United Kingdom | `sg` | Singapore |
| `de` | Germany | `hk` | Hong Kong |
| `fr` | France | `tw` | Taiwan |
| `nl` | Netherlands | `cn` | China |
| `ch` | Switzerland | `in` | India |
| `it` | Italy | `il` | Israel |
| `es` | Spain | `ae` | United Arab Emirates |
| `se` | Sweden | `sa` | Saudi Arabia |
| `ie` | Ireland | `br` | Brazil |
| `au` | Australia | `mx` | Mexico |
| `nz` | New Zealand | `za` | South Africa |

Add additional codes only when an actual calendar entry requires them, and document the addition in this file.

## Dimension 4: Industry Applicability (multi-value)

Who carries the obligation.

`horizontal` · `payments` · `finserv` · `healthcare` · `defense` · `government` · `critical-infrastructure` · `telecom` · `software-vendor` · `cloud-provider`

## Dimension 5: Technology Topic (multi-value)

The crypto surface affected.

**Protocols and ecosystems**
`tls` · `pki-webpki` · `pki-private` · `ssh` · `ipsec-vpn` · `dnssec` · `code-signing` · `email-smime` · `email-dkim` · `webauthn-fido` · `wifi-eap`

**Algorithm families**
`alg-symmetric` · `alg-asymmetric-classical` · `alg-pqc` · `alg-hash` · `alg-mode` · `alg-aead`

**Infrastructure and assurance**
`hsm-kms` · `key-mgmt` · `fips` · `common-criteria` · `tpm-tee` · `dns-root` · `entropy-rng` · `crypto-agility-inventory`

## Dimension 6: Authority Source (single-value)

The body whose decision creates the deadline. Useful for tracing the citation chain and routing monitoring duties.

`nist` · `nsa-cnsa` · `nccoe` · `ietf` · `iso-iec` · `etsi` · `ansi-x9` · `cabforum` · `pci-ssc` · `root-program-mozilla` · `root-program-chrome` · `root-program-apple` · `root-program-microsoft` · `cloud-aws` · `cloud-azure` · `cloud-gcp` · `cloud-oracle` · `vendor-library` · `vendor-runtime` · `regulator-eu` · `regulator-us-federal` · `regulator-us-state` · `regulator-sectoral` · `card-network` · `dod-pki` · `swift` · `iana-icann`

## Dimension 7: Action Profile (multi-value)

What this forces the program to actually do. Probably the highest-value tag for budget conversations.

`inventory-discovery` · `migration-multi-quarter` · `automation-required` · `attestation-audit` · `rotation-keys-certs` · `recompile-rebuild` · `procurement-new` · `vendor-recertify` · `firmware-refresh` · `trust-store-update`

## Dimension 8: Date Confidence (single-value)

`firm` · `estimated` · `draft-proposed` · `closed-historical`

## Dimension 9: HNDL Relevance (boolean)

Apply `hndl-relevant` when the event touches harvest-now-decrypt-later planning. Absent otherwise.

---

## Worked examples

### 3/15/2026 — Public TLS Certificate Lifetime Reduced to 200 Days
- **Tier:** T1
- **Domain:** §5
- **Event Type:** `lifetime-reduction`
- **Jurisdiction:** `global`
- **Country:** (none — truly global)
- **Industry:** `horizontal`
- **Topics:** `tls`, `pki-webpki`
- **Authority:** `cabforum`
- **Actions:** `automation-required`, `rotation-keys-certs`
- **Confidence:** `firm`

### 9/21/2026 — FIPS 140-2 Fully Retired
- **Tier:** T1
- **Domain:** §4
- **Event Type:** `validation-sunset`
- **Jurisdiction:** `us-federal`
- **Country:** `us`, `ca` (CSE cross-recognition)
- **Industry:** `horizontal`, `defense`, `government`
- **Topics:** `fips`, `hsm-kms`
- **Authority:** `nist`
- **Actions:** `inventory-discovery`, `migration-multi-quarter`, `firmware-refresh`, `vendor-recertify`
- **Confidence:** `firm`

### 12/31/2026 — Google Cloud PQC for Connections Fully Available
- **Tier:** T2
- **Domain:** §7 (cross-ref §3)
- **Event Type:** `milestone-program`
- **Jurisdiction:** `global`
- **Country:** (none)
- **Industry:** `horizontal`, `cloud-provider`
- **Topics:** `tls`, `alg-pqc`, `hsm-kms`, `crypto-agility-inventory`
- **Authority:** `cloud-gcp`
- **Actions:** `inventory-discovery`, `migration-multi-quarter`
- **Confidence:** `firm`
- `hndl-relevant`

### 12/11/2027 — CRA Main Obligations Apply
- **Tier:** T1
- **Domain:** §1
- **Event Type:** `deadline-regulatory`
- **Jurisdiction:** `eu`
- **Country:** `de`, `fr`, `nl`, `it`, `es`, `se`, `ie` (and other EU member states)
- **Industry:** `software-vendor`, `horizontal`
- **Topics:** `crypto-agility-inventory`, `code-signing`, `key-mgmt`
- **Authority:** `regulator-eu`
- **Actions:** `attestation-audit`, `inventory-discovery`, `migration-multi-quarter`
- **Confidence:** `firm`

---

## Hygiene

- Domain stays single-value. Tier stays single-value.
- Technology Topic and Action Profile are the most commonly multi-valued tags. Keep other multi-value tags (Industry, Country) tight — only list what materially applies.
- When Jurisdiction is `global`, leave Country empty unless a specific country adds compliance lift.
- When adding new tag values, document them here before applying to calendar entries to keep the vocabulary stable.
- Review the country list quarterly; expand only when an actual calendar entry requires it.

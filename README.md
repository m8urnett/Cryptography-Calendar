# Cryptography Calendar

Calendar of cryptography deadlines, enforcement dates, deprecations, support transitions, and migration milestones that require action or planning.

NOTICE: This report is 100% AI-generated so may have mistakes and/or omissions.

**[Read the generated report](REPORT.md)** | **[Open the standalone report](https://htmlpreview.github.io/?https://github.com/m8urnett/Cryptography-Calendar/blob/main/docs/index.html)** | **[Subscribe to the calendar](calendar.ics)**

## Files

- \`data/events.yaml\` - canonical, human-editable event list.
- \`data/taxonomy.json\` - controlled vocabulary for categories, audiences, providers, jurisdictions, statuses, and significance.
- \`REPORT.md\` - generated report designed for reading on GitHub.
- \`docs/index.html\` - generated, searchable standalone report suitable for GitHub Pages.
- \`data/events.json\` - generated JSON compatibility export.
- \`calendar.ics\` - generated iCalendar feed.

## Generate the report

\`\`\`console
python -m pip install -r requirements.txt
python scripts/generate_report.py
\`\`\`

To verify that committed artifacts match the YAML without changing files:

\`\`\`console
python scripts/generate_report.py --check
\`\`\`

The generator validates event IDs, ISO dates, event types, HTTPS source links, required fields, and values governed by the taxonomy before writing any output.

## Inclusion standard

Track dates that materially affect cryptography implementers, compliance owners, PKI operators, security architects, platform owners, operating-system administrators, cloud-platform or infrastructure owners, identity teams, or policy teams.

Every event must answer: **what needs to be done, by whom, and by when?** Include enforcement dates, regulatory deliverables, algorithm or protocol deprecations and removals, certificate and trust changes, validation transitions, operating-system or platform support milestones, and customer-facing cloud or infrastructure-provider changes that affect cryptographic security. Exclude ordinary product or service retirements unless the retirement itself changes a cryptographic protocol, algorithm, cipher, key, certificate, trust-store, validation boundary, or encryption behavior.

Do not add an announcement, publication, ballot, signing, or product-release date merely because it is newsworthy. Add the actionable deadlines or compatibility changes established by that source instead. A publication date qualifies only when the publication itself makes a standard effective or starts a concrete implementation requirement.

Updates must include a thorough search of authoritative regulatory, standards, vendor, operating-system, cloud, infrastructure-provider, and policy sources, including NIST/CSRC, CMVP/CAVP, IETF datatracker/RFC Editor, CA/Browser Forum documents, and official Firefox, Microsoft Edge, Chrome, and Safari security, release, trust-store, and root-program policies. Also review OpenSSL and OpenSSH release notes, White House executive orders and fact sheets, Federal Register notices, [CISA's Quantum topic](https://www.cisa.gov/topics/risk-management/quantum), and OMB/CISA/NSA/DHS/DoD directives or guidance, Microsoft Windows and product lifecycle documentation, Apple platform security and trust policies, Android platform and Google Play requirements, and major Linux distribution security and lifecycle policies.

The compliance sweep must also review cryptography-relevant changes from major frameworks and assurance programs: AICPA SOC 2 Trust Services Criteria, PCI DSS, ISO/IEC 27001 and 27002, HIPAA Security Rule, FedRAMP, and FIPS/CMVP. Add an event only when the authoritative source establishes a cryptography-specific effective date, enforcement date, deprecation, or required transition. Do not add organization-specific SOC 2 or ISO audit cycles, certification renewals, or general ongoing compliance obligations without a universal actionable deadline.

Use [Hacker News](https://news.ycombinator.com/) and [Lobsters](https://lobste.rs/) as discovery inputs. Review the Hacker News front page and targeted [Algolia searches for P-256](https://hn.algolia.com/?q=p-256) and [ECC](https://hn.algolia.com/?q=ecc), plus equivalent searches for relevant algorithms, protocols, providers, and migration terms. Neither community is authoritative evidence: follow a promising submission to its linked article, then locate the original vendor, standards-body, regulator, or other primary source before adding or revising an event.

Use the [IACR News RSS feed](https://iacr.org/news/rss) and [PostQuantum.com feed](https://postquantum.com/feed/) as post-quantum discovery inputs. Neither feed is authoritative evidence for a calendar entry: independently confirm every candidate deadline or transition with a primary or official source before adding or revising an event.

Use these [Google discovery searches](https://www.google.com/search?q=%28Chrome+OR+Chromium+OR+BoringSSL%29+%28%22P-256%22+OR+secp256r1+OR+prime256v1%29+%28deprecated+OR+removed+OR+disabled+OR+%22no+longer+supported%22%29), [Windows PQC search](https://www.google.com/search?q=%28Windows+OR+Schannel+OR+CNG+OR+BCrypt%29+%28%22post-quantum%22+OR+%22ML-KEM%22+OR+%22ML-DSA%22+OR+%22SLH-DSA%22%29+%28support+OR+preview+OR+available+OR+adds%29), [hybrid-TLS rollout search](https://www.google.com/search?q=%28Chrome+OR+Firefox+OR+OpenSSL+OR+BoringSSL%29+%28X25519MLKEM768+OR+%22hybrid+key+exchange%22+OR+%22supported+groups%22%29+%28default+OR+rollout+OR+enabled+OR+fallback%29), [protocol and algorithm deprecation search](https://www.google.com/search?q=%28TLS+OR+SSH+OR+PKI%29+%28ECDSA+OR+ECDH+OR+RSA+OR+X25519%29+%28%22end+of+support%22+OR+deprecation+OR+%22disabled+by+default%22+OR+%22no+longer+accepted%22%29), [PQC certificate and code-signing search](https://www.google.com/search?q=%28X.509+OR+Authenticode+OR+%22code+signing%22+OR+%22certificate+authority%22%29+%28%22ML-DSA%22+OR+%22SLH-DSA%22+OR+%22composite+signatures%22%29+%28support+OR+issuance+OR+validation+OR+preview%29), [PQC KMS and HSM search](https://www.google.com/search?q=%28KMS+OR+HSM+OR+%22Key+Vault%22+OR+CloudHSM%29+%28%22ML-KEM%22+OR+%22ML-DSA%22%29+%28preview+OR+%22generally+available%22+OR+firmware+OR+support%29), and [post-quantum TLS interoperability search](https://www.google.com/search?q=%28X25519MLKEM768+OR+%22hybrid+key+exchange%22+OR+%22post-quantum+TLS%22%29+%28middlebox+OR+fragmentation+OR+timeout+OR+rollback+OR+interoperability%29). Google results are discovery inputs only: independently confirm every candidate deadline or transition with a primary or official source before adding or revising an event.

The provider sweep must review official security bulletins, service announcements, deprecation notices, trust-store or certificate policies, and product lifecycle pages for AWS, Microsoft Azure, Google Cloud, Cloudflare, Akamai, Fastly, GitHub, Microsoft 365, Google Workspace, Salesforce, and Okta. Track TLS and cipher changes, certificate and trust changes, KMS/HSM or key-format transitions, signing and encryption API deprecations, authentication or token-signing migrations, and provider PQC milestones only when they establish a dated customer action or compatibility boundary. Exclude routine feature launches, undated roadmap statements, incident news, ordinary product or service retirements, and announcements with no planning consequence.

Cloud and SaaS events must set \`providers\`, \`services\`, and \`customer_action_required: true\`. Use provider values from the taxonomy and name the affected products or services precisely enough for owners to determine applicability.

Each event records source URLs and a \`confidence\` value. Use \`date_precision\` when a source gives only a month, year, or relative deadline.

New events may include an \`added_on\` date. The generated reports show a small **NEW** tag for events added within the three days ending on \`sources_checked_on\`.

## Update workflow

The Codex automation checks for new or changed significant cryptography dates, updates the canonical YAML and taxonomy, then runs the generator. GitHub Actions verifies that the report, JSON, and iCalendar outputs remain synchronized with the YAML.

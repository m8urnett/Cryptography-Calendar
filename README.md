# Cryptography Calendar

Calendar of cryptography deadlines, enforcement dates, deprecations, support transitions, and migration milestones that require action or planning.

**[Read the generated report](REPORT.md)** | **[Open the standalone report](docs/index.html)** | **[Subscribe to the calendar](calendar.ics)**

## Files

- \`data/events.yaml\` - canonical, human-editable event list.
- \`data/taxonomy.json\` - controlled vocabulary for categories, audiences, jurisdictions, statuses, and significance.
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

Track dates that materially affect cryptography implementers, compliance owners, PKI operators, security architects, platform owners, operating-system administrators, or policy teams.

Every event must answer: **what needs to be done, by whom, and by when?** Include enforcement dates, regulatory deliverables, algorithm or protocol deprecations and removals, certificate and trust changes, validation transitions, and operating-system or platform support milestones that affect cryptographic security.

Do not add an announcement, publication, ballot, signing, or product-release date merely because it is newsworthy. Add the actionable deadlines or compatibility changes established by that source instead. A publication date qualifies only when the publication itself makes a standard effective or starts a concrete implementation requirement.

Updates must include a thorough search of authoritative regulatory, standards, vendor, operating-system, and policy sources, including NIST/CSRC, CMVP/CAVP, IETF datatracker/RFC Editor, CA/Browser Forum documents, official browser/root-program policies, OpenSSL and OpenSSH release notes, White House executive orders and fact sheets, Federal Register notices, OMB/CISA/NSA/DHS/DoD directives or guidance, Microsoft Windows and product lifecycle documentation, Apple platform security and trust policies, Android platform and Google Play requirements, and major Linux distribution security and lifecycle policies.

Each event records source URLs and a \`confidence\` value. Use \`date_precision\` when a source gives only a month, year, or relative deadline.

## Update workflow

The Codex automation checks for new or changed significant cryptography dates, updates the canonical YAML and taxonomy, then runs the generator. GitHub Actions verifies that the report, JSON, and iCalendar outputs remain synchronized with the YAML.

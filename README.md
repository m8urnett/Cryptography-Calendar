# Cryptography Calendar

Calendar of important cryptography dates, deadlines, and ecosystem changes.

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

The generator validates event IDs, ISO dates, HTTPS source links, required fields, and values governed by the taxonomy before writing any output.

## Inclusion standard

Track dates that materially affect cryptography implementers, compliance owners, PKI operators, security architects, or policy teams.

Updates must include a thorough search of authoritative regulatory, standards, and policy sources, including NIST/CSRC, CMVP/CAVP, IETF datatracker/RFC Editor, CA/Browser Forum documents, official browser/root-program policies, OpenSSL release policy and roadmap pages, White House executive orders and fact sheets, Federal Register notices, OMB/CISA/NSA/DHS/DoD directives or guidance, and other primary sources relevant to cryptography deadlines or changes.

Each event records source URLs and a \`confidence\` value. Use \`date_precision\` when a source gives only a month, year, or relative deadline.

## Update workflow

The Codex automation checks for new or changed significant cryptography dates, updates the canonical YAML and taxonomy, then runs the generator. GitHub Actions verifies that the report, JSON, and iCalendar outputs remain synchronized with the YAML.

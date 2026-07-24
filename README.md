# Cryptography Calendar

Calendar of important cryptography dates, deadlines, and ecosystem changes.

## Files

- `data/events.json` - canonical machine-readable event list.
- `data/taxonomy.json` - controlled vocabulary for categories, audiences, jurisdictions, statuses, and significance levels.
- `calendar.ics` - importable iCalendar feed generated from `data/events.json`.

## Inclusion Standard

Track dates that materially affect cryptography implementers, compliance owners, PKI operators, security architects, or policy teams.

Updates must include a thorough search of authoritative regulatory, standards, and policy sources, including NIST/CSRC, CMVP/CAVP, IETF datatracker/RFC Editor, CA/Browser Forum documents, official browser/root-program policies, OpenSSL release policy and roadmap pages, White House executive orders and fact sheets, Federal Register notices, OMB/CISA/NSA/DHS/DoD directives or guidance, and other primary sources relevant to cryptography deadlines or changes.

Each event records source URLs and a `confidence` value. Use `date_precision` when a source gives only a month, year, or relative deadline.

## Update Workflow

This repository is maintained by a Codex automation that checks for new or changed significant cryptography dates and updates the taxonomy, structured event list, and iCalendar export when needed.

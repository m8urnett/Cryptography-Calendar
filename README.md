# Cryptography Calendar

Calendar of important cryptography dates, deadlines, and ecosystem changes.

## Files

- `data/events.json` - canonical machine-readable event list.
- `data/taxonomy.json` - controlled vocabulary for categories, audiences, jurisdictions, statuses, and significance levels.
- `calendar.ics` - importable iCalendar feed generated from `data/events.json`.

## Inclusion Standard

Track dates that materially affect cryptography implementers, compliance owners, PKI operators, security architects, or policy teams. Prefer primary sources such as NIST/CSRC, IETF datatracker/RFCs, CA/Browser Forum documents, official root-program policy, OpenSSL release policy, and government directives.

Each event records source URLs and a `confidence` value. Use `date_precision` when a source gives only a month, year, or relative deadline.

## Update Workflow

This repository is maintained by a Codex automation that checks for new or changed significant cryptography dates and updates the taxonomy, structured event list, and iCalendar export when needed.

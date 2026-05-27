# Cryptography Calendar — Entry Schema

Schema for storing entries in the Cryptography & Security Lifecycle Calendar. Pairs with `Topics.md` (domains, tiers, scope) and `Tag_Taxonomy.md` (tag values).

## Storage

One YAML file per entry under `entries/`, named with the entry ID. Rationale: each entry gets its own git history, entries sort by ID (which leads with the date), and the format is grep- and tooling-friendly.

```
calendar/
  Topics.md
  Tag_Taxonomy.md
  Schema.md           ← this file
  entries/
    2026-03-15-tls-lifetime-200d.yaml
    2026-09-21-fips-140-2-retired.yaml
    ...
```

## Entry format

```yaml
# required
id: 2026-09-21-fips-140-2-retired
date: 2026-09-21
title: FIPS 140-2 Fully Retired
tier: T1
domain: 4
summary: >
  All FIPS 140-2 module validations transition to historical status, ending
  their acceptability for regulated federal deployments. Organizations operating
  HSMs, OS crypto providers, cloud FIPS endpoints, or embedded devices must
  ensure migration to validated 140-3 modules and updated firmware.
reference: https://csrc.nist.gov/projects/fips-140-3-transition-effort

# tag dimensions (see Tag_Taxonomy.md for valid values)
event_type: validation-sunset
jurisdiction: us-federal
country: [us, ca]
industry: [horizontal, defense, government]
topics: [fips, hsm-kms]
authority: nist
actions: [inventory-discovery, migration-multi-quarter, firmware-refresh, vendor-recertify]
date_confidence: firm
hndl_relevant: false

# optional
cross_refs: []
internal_dependency: null
last_reviewed: 2026-05-27
```

## Field reference

### Required

| Field | Type | Notes |
|---|---|---|
| `id` | string | Stable slug: `YYYY-MM-DD-short-name`. Never reused, never renamed. |
| `date` | ISO date | The deadline or effective date. |
| `title` | string | Short, headline-style. |
| `tier` | `T1` \| `T2` \| `T3` | Per `Topics.md`. |
| `domain` | integer 1–12 | Primary domain per `Topics.md`. Single value — use `cross_refs` for secondary domains. |
| `summary` | string | Two to four sentences on operational impact. |
| `reference` | URL | Authoritative source. |

### Tags

All values come from `Tag_Taxonomy.md`. Cardinality matches the taxonomy:

| Field | Cardinality |
|---|---|
| `event_type` | single |
| `jurisdiction` | single |
| `country` | list (may be empty) |
| `industry` | list |
| `topics` | list |
| `authority` | single |
| `actions` | list |
| `date_confidence` | single |
| `hndl_relevant` | boolean (default `false`) |

### Optional

| Field | Type | Notes |
|---|---|---|
| `cross_refs` | list of entry IDs | Other entries this depends on, supersedes, or is related to. |
| `internal_dependency` | string \| null | Internal control, program, or system this entry maps to. Free-form. |
| `last_reviewed` | ISO date | Per `Topics.md`, estimated dates must be re-validated quarterly. |

## Rules

- One entry per event. Cross-reference, never duplicate.
- `id` is immutable. If an event is cancelled or replaced, mark it (see below) — don't delete or rename.
- `date` may change. Update `date` and bump `last_reviewed`. Don't change `id` to match.
- Past events stay in `entries/` for one calendar year, then move to `entries/archive/`. Exception: events that continue to drive program work (e.g., FIPS 140-2 retirement during the 140-3 transition tail) stay until the program closes.
- Superseded or cancelled entries: set `date_confidence: closed-historical` and add a note in `summary`. Keep the file.

## Validation

A minimal lint check should verify:

- Required fields present.
- `tier`, `domain`, and all tag values are in the allowed vocabulary from `Topics.md` and `Tag_Taxonomy.md`.
- `id` starts with `date` in `YYYY-MM-DD` form.
- `cross_refs` IDs all exist.
- When `jurisdiction: global`, `country` is empty (warning, not error — exceptions allowed per taxonomy).

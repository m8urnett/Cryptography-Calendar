#!/usr/bin/env python3
"""Generate the human and machine-readable calendar artifacts from YAML."""

from __future__ import annotations

import argparse
import html
import json
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {"id", "title", "date", "date_precision", "event_type", "status", "categories",
            "audiences", "jurisdiction", "significance", "summary", "action",
            "sources", "confidence"}
PRIORITY = {"critical": 0, "high": 1, "medium": 2, "low": 3}
PROVIDER_CATEGORIES = {"cloud_platform", "saas_platform"}


def args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    return parser.parse_args()


def event_date(event):
    value = event["date"]
    return value if isinstance(value, date) else date.fromisoformat(str(value))


def label(value):
    special = {"pqc": "PQC", "pki": "PKI", "us": "U.S."}
    return " ".join(special.get(part, part.capitalize()) for part in value.split("_"))


def display_date(event):
    value, precision = event_date(event), event["date_precision"]
    if precision == "year":
        return f"{value.year} (expected)"
    if precision == "month":
        return value.strftime("%B %Y")
    suffix = " (calculated)" if precision == "relative" else ""
    return value.strftime("%b %d, %Y").replace(" 0", " ") + suffix


def is_new(event, as_of):
    added_on = event.get("added_on")
    if not added_on:
        return False
    added = date.fromisoformat(str(added_on))
    return as_of - timedelta(days=3) <= added <= as_of


def new_tag(event, as_of):
    return "<small>NEW</small> " if is_new(event, as_of) else ""


def source_name(url):
    host = urlparse(url).netloc.removeprefix("www.")
    return {"csrc.nist.gov": "NIST CSRC", "nist.gov": "NIST",
            "whitehouse.gov": "White House", "cabforum.org": "CA/B Forum",
            "raw.githubusercontent.com": "CA/B Forum requirements",
            "googlechrome.github.io": "Chrome Root Program",
            "openssl-library.org": "OpenSSL"}.get(host, host)


def links(event):
    return ", ".join(f"[{source_name(url)}]({url})" for url in event["sources"])


def load_and_validate():
    data = yaml.safe_load((ROOT / "data/events.yaml").read_text(encoding="utf-8"))
    taxonomy = json.loads((ROOT / "data/taxonomy.json").read_text(encoding="utf-8"))
    errors, seen = [], set()
    if data.get("schema_version") != taxonomy.get("schema_version"):
        errors.append("events.yaml and taxonomy.json schema versions must match")
    vocab = {"categories": set(taxonomy["categories"]),
             "audiences": set(taxonomy["audiences"])}
    singular = {"jurisdiction": set(taxonomy["jurisdictions"]),
                "status": set(taxonomy["status"]),
                "significance": set(taxonomy["significance"]),
                "date_precision": set(taxonomy["date_precision"]),
                "event_type": set(taxonomy["event_type"])}
    for index, event in enumerate(data.get("events", []), 1):
        missing = REQUIRED - set(event)
        if missing:
            errors.append(f"event {index} missing {sorted(missing)}")
            continue
        if event["id"] in seen:
            errors.append(f"duplicate id {event['id']}")
        seen.add(event["id"])
        try:
            event_date(event)
        except ValueError:
            errors.append(f"{event['id']}: invalid date")
        if "added_on" in event:
            try:
                date.fromisoformat(str(event["added_on"]))
            except ValueError:
                errors.append(f"{event['id']}: invalid added_on date")
        for field, allowed in vocab.items():
            unknown = set(event[field]) - allowed
            if unknown:
                errors.append(f"{event['id']}: unknown {field} {sorted(unknown)}")
        for field, allowed in singular.items():
            if event[field] not in allowed:
                errors.append(f"{event['id']}: unknown {field} {event[field]}")
        providers = event.get("providers", [])
        if "providers" in event and (not isinstance(providers, list) or not providers):
            errors.append(f"{event['id']}: providers must be a non-empty list")
        elif isinstance(providers, list):
            unknown_providers = set(providers) - set(taxonomy["providers"])
            if unknown_providers:
                errors.append(f"{event['id']}: unknown providers {sorted(unknown_providers)}")
        services = event.get("services", [])
        if "services" in event and (not isinstance(services, list) or not services or
                                    any(not isinstance(service, str) or not service.strip()
                                        for service in services)):
            errors.append(f"{event['id']}: services must be a non-empty list of names")
        if "customer_action_required" in event and not isinstance(event["customer_action_required"], bool):
            errors.append(f"{event['id']}: customer_action_required must be true or false")
        if set(event["categories"]) & PROVIDER_CATEGORIES:
            missing_provider_fields = {"providers", "services", "customer_action_required"} - set(event)
            if missing_provider_fields:
                errors.append(f"{event['id']}: provider event missing {sorted(missing_provider_fields)}")
            elif event["customer_action_required"] is not True:
                errors.append(f"{event['id']}: provider events must require a customer action")
        if not event["sources"] or any(not url.startswith("https://") for url in event["sources"]):
            errors.append(f"{event['id']}: sources must be HTTPS URLs")
    if errors:
        raise ValueError("\n".join(errors))
    return data, taxonomy


def markdown(data, taxonomy):
    events = sorted(data["events"], key=lambda e: (event_date(e), PRIORITY[e["significance"]]))
    as_of = date.fromisoformat(str(data["sources_checked_on"]))
    future = [e for e in events if event_date(e) >= as_of]
    horizon = [e for e in future if (event_date(e) - as_of).days <= 365]
    counts = Counter(c for e in events for c in e["categories"])
    year_values = sorted({event_date(e).year for e in events})
    checked = as_of.strftime("%B %d, %Y").replace(" 0", " ")
    out = [
        '<div align="center">', "", "# Cryptography Calendar Report", "",
        "**Standards, policy, ecosystem changes, and migration deadlines**", "",
        f"Current through **{checked}** | [Subscribe](calendar.ics) | [YAML source](data/events.yaml)",
        "", "</div>", "",
        "> Generated file. Edit <code>data/events.yaml</code> and run <code>python scripts/generate_report.py</code>.", "",
        "## Jump to year", "",
        " | ".join(f"[{year}](#{year})" for year in year_values), "",
        "## Action horizon", "",
        "Events in the next 12 months from the source review date.", "",
        "| Date | Type | Priority | Event | Required attention |",
        "| --- | --- | --- | --- | --- |",
    ]
    for e in horizon:
        out.append(f"| {display_date(e)} | {label(e['event_type'])} | **{label(e['significance'])}** | {new_tag(e, as_of)}**{e['title']}**<br>{links(e)} | {e['action']} |")
    if not horizon:
        out.append("| - | - | - | No events in the next 12 months. | - |")
    out += ["", "## Complete timeline", ""]
    years = defaultdict(list)
    for e in events:
        years[event_date(e).year].append(e)
    for year, items in years.items():
        out += [f"### {year}", "", "| Date | Event | Scope | Status |", "| --- | --- | --- | --- |"]
        for e in items:
            scope = ", ".join(label(c) for c in e["categories"])
            if e.get("providers"):
                scope += "<br>" + ", ".join(label(provider) for provider in e["providers"])
            if e.get("services"):
                scope += "<br>" + ", ".join(e["services"])
            out.append(f"| {display_date(e)} | {new_tag(e, as_of)}**{e['title']}**<br>{e['summary']}<br>*Action:* {e['action']}<br>*Sources:* {links(e)} | {label(e['event_type'])}<br>{scope}<br>{label(e['jurisdiction'])} | {label(e['status'])}<br>**{label(e['significance'])}** |")
        out.append("")
    out += ["## Coverage", "", "| Category | Events | Definition |", "| --- | ---: | --- |"]
    for category, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        out.append(f"| {label(category)} | {count} | {taxonomy['categories'][category]} |")
    out += ["", "## Method", "",
            "Every update includes a thorough sweep of primary regulatory, standards, policy, operating-system, cloud, and SaaS sources, including official lifecycle and deprecation notices from the major providers listed in the taxonomy.", "",
            "Approximate and calculated dates are explicitly labeled; source URLs and confidence remain in the YAML.", ""]
    return "\n".join(out)


def html_report(data):
    events = sorted(data["events"], key=lambda e: (event_date(e), PRIORITY[e["significance"]]))
    as_of = date.fromisoformat(str(data["sources_checked_on"]))
    future = [e for e in events if event_date(e) >= as_of]
    hosts = {urlparse(url).netloc for e in events for url in e["sources"]}
    categories = sorted({c for e in events for c in e["categories"]}, key=label)
    year_values = sorted({event_date(e).year for e in events})
    cards = []
    seen_years = set()
    for e in events:
        tags = ("<span>NEW</span>" if is_new(e, as_of) else "") + f"<span>{html.escape(label(e['event_type']))}</span>" + "".join(f"<span>{html.escape(label(c))}</span>" for c in e["categories"])
        refs = " ".join(f'<a href="{html.escape(url)}">{html.escape(source_name(url))}</a>' for url in e["sources"])
        search = " ".join([e["title"], e["summary"], e["action"], *e["categories"],
                           *e["audiences"], *e.get("providers", []), *e.get("services", [])]).lower()
        d = event_date(e)
        year_anchor = f' id="year-{d.year}"' if d.year not in seen_years else ""
        seen_years.add(d.year)
        cards.append(f'<article class="event"{year_anchor} data-category="{" ".join(e["categories"])}" data-priority="{e["significance"]}" data-search="{html.escape(search)}"><div class="date"><strong>{d:%b}</strong><b>{d.day}</b><small>{d.year}</small></div><div class="body"><div class="tags"><i class="{e["significance"]}">{label(e["significance"])}</i>{tags}</div><h2>{html.escape(e["title"])}</h2><p>{html.escape(e["summary"])}</p><div class="action"><b>Action</b>{html.escape(e["action"])}</div><div class="foot"><span>{html.escape(", ".join(label(a) for a in e["audiences"]))}</span><span>{refs}</span></div></div></article>')
    options = "".join(f'<option value="{c}">{html.escape(label(c))}</option>' for c in categories)
    year_links = "".join(f'<a href="#year-{year}">{year}</a>' for year in year_values)
    checked = as_of.strftime("%B %d, %Y").replace(" 0", " ")
    template = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cryptography Calendar</title><style>
:root{--ink:#17212b;--muted:#63707d;--line:#dce2e7;--paper:#fff;--wash:#f4f7f8;--teal:#087f8c;--red:#b42318;--amber:#9a6700;--blue:#175cd3}*{box-sizing:border-box}body{margin:0;background:var(--wash);color:var(--ink);font:15px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:0}header{background:#132a33;color:#fff;border-bottom:5px solid #35a7a0}.wrap{width:min(1120px,calc(100% - 32px));margin:auto}header .wrap{padding:48px 0 42px}h1{font-size:clamp(34px,5vw,64px);line-height:1.05;margin:0 0 12px;letter-spacing:0}.lede{max-width:750px;color:#d9e4e7;font-size:18px}.updated{color:#a9c3c8}.updated a{color:#fff}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#afbbc1;border:1px solid #afbbc1;margin:28px 0}.stat{background:#fff;padding:20px}.stat b{display:block;font-size:28px}.stat span{color:var(--muted)}.controls{display:grid;grid-template-columns:1fr 220px 180px;gap:12px;position:sticky;top:0;background:rgba(244,247,248,.96);padding:14px 0;z-index:2}input,select{height:44px;border:1px solid #aeb9c1;border-radius:6px;background:#fff;padding:0 12px;font:inherit}.timeline{display:grid;gap:12px;padding-bottom:56px}.event{display:grid;grid-template-columns:96px 1fr;background:#fff;border:1px solid var(--line);border-left:5px solid var(--teal);border-radius:6px;overflow:hidden}.date{display:flex;flex-direction:column;align-items:center;justify-content:center;background:#eef5f5;border-right:1px solid var(--line);text-transform:uppercase}.date strong{color:#176b72}.date b{font-size:32px;line-height:1.1}.date small{color:var(--muted)}.body{padding:19px 22px}.body h2{font-size:20px;line-height:1.25;margin:8px 0}.body p{margin:0 0 13px;color:#3d4a55}.tags{display:flex;flex-wrap:wrap;gap:6px}.tags span,.tags i{font-style:normal;font-size:11px;border:1px solid var(--line);border-radius:99px;padding:2px 8px;text-transform:uppercase;font-weight:700}.tags i{color:#fff;border:0}.critical{background:var(--red)}.high{background:var(--amber)}.medium{background:var(--blue)}.low{background:#667085}.action{border-left:3px solid #35a7a0;background:#f3f8f8;padding:9px 12px;margin:12px 0}.action b{display:block;font-size:11px;text-transform:uppercase;color:#176b72}.foot{display:flex;justify-content:space-between;gap:18px;color:var(--muted);font-size:13px}.foot a{color:#176b72;margin-left:10px}.empty{display:none;padding:32px;background:#fff;text-align:center}footer{border-top:1px solid var(--line);padding:25px 0 45px;color:var(--muted)}footer a{color:#176b72}@media(max-width:760px){header .wrap{padding:34px 0}.stats{grid-template-columns:1fr 1fr}.controls{grid-template-columns:1fr;position:static}.event{grid-template-columns:72px 1fr}.body{padding:16px}.foot{display:block}.foot span{display:block;margin-top:8px}}
</style></head><body><header><div class="wrap"><h1>Cryptography Calendar</h1><p class="lede">Significant standards, policy changes, migration milestones, and operational deadlines, grounded in primary sources.</p><p class="updated">Sources reviewed through <b>__CHECKED__</b> | <a href="calendar.ics">Subscribe</a> | <a href="data/events.yaml">YAML source</a></p></div></header><main class="wrap"><section class="stats"><div class="stat"><b>__TOTAL__</b><span>tracked events</span></div><div class="stat"><b>__FUTURE__</b><span>future milestones</span></div><div class="stat"><b>__CRITICAL__</b><span>critical future dates</span></div><div class="stat"><b>__SOURCES__</b><span>source domains</span></div></section><section class="controls"><input id="search" type="search" placeholder="Search events, actions, or audiences"><select id="category"><option value="">All categories</option>__OPTIONS__</select><select id="priority"><option value="">All priorities</option><option>critical</option><option>high</option><option>medium</option><option>low</option></select></section><section class="timeline">__CARDS__</section><div id="empty" class="empty">No events match these filters.</div></main><footer><div class="wrap">Generated from <a href="data/events.yaml">data/events.yaml</a>.</div></footer><script>const s=document.querySelector("#search"),c=document.querySelector("#category"),p=document.querySelector("#priority"),es=[...document.querySelectorAll(".event")],empty=document.querySelector("#empty");function filter(){let n=0;for(const e of es){const show=(!s.value||e.dataset.search.includes(s.value.toLowerCase()))&&(!c.value||e.dataset.category.split(" ").includes(c.value))&&(!p.value||e.dataset.priority===p.value);e.hidden=!show;if(show)n++}empty.style.display=n?"none":"block"}s.oninput=c.onchange=p.onchange=filter;</script></body></html>"""
    return (template.replace("__CHECKED__", checked).replace("__TOTAL__", str(len(events)))
            .replace("__FUTURE__", str(len(future)))
            .replace("__CRITICAL__", str(sum(e["significance"] == "critical" for e in future)))
            .replace("__SOURCES__", str(len(hosts))).replace("__OPTIONS__", options)
            .replace("</style>", ".year-nav{display:flex;align-items:center;gap:8px;overflow-x:auto;padding:0 0 16px}.year-nav strong{margin-right:4px;white-space:nowrap}.year-nav a{flex:0 0 auto;color:#176b72;background:#fff;border:1px solid #aeb9c1;border-radius:6px;padding:6px 11px;text-decoration:none;font-weight:700}.year-nav a:hover{border-color:#087f8c;background:#eef8f8}.event{scroll-margin-top:78px}</style>")
            .replace('<section class="controls">', f'<nav class="year-nav" aria-label="Jump to year"><strong>Jump to year</strong>{year_links}</nav><section class="controls">')
            .replace("__CARDS__", "".join(cards)))


def ics(data):
    stamp = str(data["generated_on"]).replace("-", "") + "T000000Z"
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Cryptography Calendar//Generator//EN",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Cryptography Calendar"]
    esc = lambda value: str(value).replace("\\", "\\\\").replace("\n", "\\n").replace(",", "\\,").replace(";", "\\;")
    for e in sorted(data["events"], key=event_date):
        lines += ["BEGIN:VEVENT", f"UID:{esc(e['id'])}@cryptography-calendar",
                  f"DTSTAMP:{stamp}", f"DTSTART;VALUE=DATE:{event_date(e):%Y%m%d}",
                  f"SUMMARY:{esc(e['title'])}", f"CATEGORIES:{esc(','.join(e['categories']))}",
                  f"DESCRIPTION:{esc(e['summary'] + chr(10) + 'Action: ' + e['action'])}",
                  f"URL:{e['sources'][0]}", "END:VEVENT"]
    return "\r\n".join(lines + ["END:VCALENDAR"]) + "\r\n"


def write(path, content, check):
    current = path.read_bytes().decode("utf-8") if path.exists() else None
    if current is not None and current.replace("\r\n", "\n") == content.replace("\r\n", "\n"):
        return True
    if check:
        print(f"out of date: {path.relative_to(ROOT)}", file=sys.stderr)
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="")
    print(f"generated {path.relative_to(ROOT)}")
    return True


def main():
    options = args()
    data, taxonomy = load_and_validate()
    outputs = {ROOT / "REPORT.md": markdown(data, taxonomy),
               ROOT / "docs/index.html": html_report(data),
               ROOT / "data/events.json": json.dumps(data, indent=2, ensure_ascii=True) + "\n",
               ROOT / "calendar.ics": ics(data)}
    return 0 if all(write(path, content, options.check) for path, content in outputs.items()) else 1


if __name__ == "__main__":
    raise SystemExit(main())

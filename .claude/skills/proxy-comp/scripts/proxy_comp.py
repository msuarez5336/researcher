#!/usr/bin/env python3
"""Proxy compensation extraction: fetch, extract cited values, pay-ratio candidates, standard table.

Depends on edgartools==6.5.0 (pinned: reuses private table helpers from edgar.proxy.html_extractor).
Needs EDGAR_IDENTITY="Name email" in the environment (SEC fair-access policy); edgartools rate-limits.

Subcommands (run from repo root; RUN is a folder like proxy/2026-12-04-mag7):
  fetch   RUN TICKER...          latest DEF 14A (+ later proxy amendments listed) -> RUN/filings/, RUN/meta/
  extract RUN [TICKER...]        SCT + director comp with page, section and row snippet -> RUN/values/<T>.jsonl
  supplements RUN [TICKER...]    screen DEFA14A/DEFR14A filed after the DEF 14A for comp-table corrections
  ratio   RUN [TICKER...]        pay-ratio candidate passages for the LLM step -> RUN/llm/<T>_ratio_candidates.md
  cdna    RUN [TICKER...]        CD&A excerpt with page markers + base record for Modules 2-3 -> RUN/llm/
  verify-batch RUN [TICKER...]   sample load-bearing Module 2-3 values + cited page for a fresh verifier -> RUN/verify/
  table   RUN                    merge values + checked LLM values -> RUN/out/standard_table.csv
"""
import argparse, csv, json, os, re, sys
from pathlib import Path

PB = "␞"   # page-break sentinel inserted into the HTML tree
STD_COLUMNS = ["Company", "Ticker", "CIK", "Fiscal year (FYE date)", "Executive", "Title", "Module",
               "Data element", "Value", "Unit / currency", "Value type", "Source form", "Filing date",
               "Section / table", "Page", "URL", "Notes / flags"]
SCT_COLS = ["salary", "bonus", "stock_awards", "option_awards", "non_equity_incentive",
            "pension_change", "other_compensation", "total"]
SCT_LABELS = {"salary": "Salary", "bonus": "Bonus", "stock_awards": "Stock awards",
              "option_awards": "Option awards", "non_equity_incentive": "Non-equity incentive plan compensation",
              "pension_change": "Change in pension value and NQDC earnings",
              "other_compensation": "All other compensation", "total": "Total"}
DIR_COLS = ["fees_earned", "stock_awards", "option_awards", "non_equity_incentive",
            "pension_change", "other_compensation", "total"]
DIR_LABELS = {"fees_earned": "Fees earned or paid in cash", "stock_awards": "Stock awards",
              "option_awards": "Option awards", "non_equity_incentive": "Non-equity incentive plan compensation",
              "pension_change": "Change in pension value and NQDC earnings",
              "other_compensation": "All other compensation", "total": "Total"}
DASH_RE = re.compile(r"^[\s—–―‒−\-]+$")
FOOTNOTE_RE = re.compile(r"(?:\(\d+\))+\s*$")
ZW_RE = re.compile(r"[​­﻿]")


def norm_ws(s):
    return re.sub(r"\s+", " ", ZW_RE.sub("", (s or "").replace("\xa0", " "))).strip()


# ── fetch ────────────────────────────────────────────────────────────

def _edgar():
    ident = os.environ.get("EDGAR_IDENTITY")
    if not ident:
        sys.exit("EDGAR_IDENTITY is not set. SEC requires 'Name email': export EDGAR_IDENTITY=...")
    from edgar import set_identity
    set_identity(ident)


def cmd_fetch(run, tickers):
    _edgar()
    from edgar import Company
    (run / "filings").mkdir(parents=True, exist_ok=True); (run / "meta").mkdir(exist_ok=True)
    for t in tickers:
        co = Company(t)
        f = co.get_filings(form="DEF 14A").latest()
        html = f.html()
        path = run / "filings" / f"{t}_{f.accession_no}.html"
        path.write_text(html)
        others = co.get_filings(form=["DEFA14A", "DEFR14A", "PRE 14A", "DEF 14A"]).to_pandas()
        later = others[(others.filing_date.astype(str) > str(f.filing_date)) & (others.form != "DEF 14A")]
        tenk = co.get_filings(form=["10-K", "10-K/A"]).to_pandas()[["form", "filing_date", "reportDate", "accession_number"]]
        meta = dict(ticker=t, company=co.name, cik=str(co.cik), form=f.form, filing_date=str(f.filing_date),
                    accession=f.accession_no, url=f.document.url, index_url=f.homepage_url, html=str(path),
                    later_proxy_filings=later[["form", "filing_date", "accession_number"]].astype(str).to_dict("records"),
                    tenk_periods=tenk.astype(str).head(6).to_dict("records"))
        (run / "meta" / f"{t}.json").write_text(json.dumps(meta, indent=1))
        print(f"{t}: {f.form} filed {f.filing_date} -> {path.name}; later proxy filings: {len(later)}")


# ── page map ─────────────────────────────────────────────────────────

def load_tree(html_path):
    """Parse the filing and insert a sentinel at every CSS page break."""
    from lxml import html as LH
    tree = LH.fromstring(Path(html_path).read_bytes())
    for el in list(tree.iter()):
        st = (el.get("style") or "").lower().replace(" ", "")
        if "page-break-before:always" in st or "break-before:page" in st:
            m = LH.Element("span"); m.text = PB; el.addprevious(m)
        if "page-break-after:always" in st or "break-after:page" in st:
            m = LH.Element("span"); m.text = PB; el.addnext(m)
    return tree


def page_texts(tree):
    """Text per HTML page (footnote superscripts excluded, as in edgartools' cell text)."""
    txt = "".join(tree.xpath("//text()[not(ancestor::sup)]"))
    return [norm_ws(p) for p in txt.split(PB)]


def printed_page_numbers(pages, window=8):
    """Printed page number per HTML page, read from footers/headers.

    Candidates are small numbers in each page's first and last 80 characters. A candidate is
    accepted only if it agrees with the locally most common offset (printed - HTML index), so a
    stray footnote number can't shift the whole document. Returns None where unconfirmed.
    """
    from collections import Counter
    cands = []
    for p in pages:
        found = set()
        for part in (p[:80], p[-80:]):
            part = re.sub(r"(?i)\b(19|20)\d\d\b", " ", part)
            found |= {int(n) for n in re.findall(r"(?<![\d,$])(\d{1,3})(?![\d,%])", part)}
        cands.append(found)
    out = []
    for i in range(len(pages)):
        lo, hi = max(0, i - window), min(len(pages), i + window + 1)
        offs = Counter(n - j for j in range(lo, hi) for n in cands[j])
        best = [o for o, c in offs.most_common(3) if c >= 3]
        out.append(next((i + o for o in best if (i + o) in cands[i]), None))
    return out


def element_page(tree, el):
    """1-based HTML page index of an element = page-break sentinels before it + 1."""
    n = 0
    for x in tree.iter():
        if x is el:
            return n + 1
        if x.text == PB and x.tag == "span" and len(x) == 0:
            n += 1
    return None


def page_label(idx, printed):
    if idx is None:
        return "Not determined"
    p = printed[idx - 1] if idx - 1 < len(printed) else None
    return f"{p}" if p is not None else f"HTML page {idx} (no printed number)"


def heading_before(table_el, anchors, max_chars=120):
    """Nearest preceding short block naming the table (contains an anchor), else ''."""
    for block in table_el.xpath("preceding::*[self::p or self::div or self::span or self::b or self::font or self::td][position() <= 60]")[::-1]:
        t = norm_ws(block.text_content())
        if 3 < len(t) <= max_chars and PB not in t and any(a in t.lower() for a in anchors):
            return t
    return ""


def split_rows(hx, grid, filled, **kw):
    """edgartools' header/data split, but rows whose values are all dashes count as data."""
    orig = hx._is_data_row
    def is_data(row):
        if orig(row):
            return True
        cells = [norm_ws(c) for c in row if norm_ws(c)]
        return len(cells) >= 2 and re.search(r"[A-Za-z]{2}", cells[0]) is not None and \
            all(DASH_RE.match(c) or c == "$" for c in cells[1:])
    hx._is_data_row = is_data
    try:
        headers, rows = hx._split_header_data(grid, filled=filled, **kw)
        raw = grid[len(grid) - len(rows):]   # unaligned rows, same order: used for verbatim snippets
        return headers, rows, raw
    finally:
        hx._is_data_row = orig


# ── extract ──────────────────────────────────────────────────────────

def _fye(meta, fy):
    for r in meta.get("tenk_periods", []):
        if r.get("reportDate", "")[:4] == str(fy) and r.get("form") == "10-K":
            return r["reportDate"], f"10-K filed {r['filing_date']} period of report"
    return None, "FYE not found among recent 10-K periods"


def _clean_value(raw):
    """Value as disclosed: footnote markers and '$' removed, dashes kept as shown."""
    v = norm_ws(FOOTNOTE_RE.sub("", ZW_RE.sub("", raw or ""))).replace("$", "").strip()
    if not v:
        return "", "blank cell"
    if DASH_RE.match(v):
        return "—", "shown as a dash"
    return v, ""


TITLE_START = (r"Chief|President|Senior|Executive|Vice|SVP|EVP|CEO|CFO|COO|CTO|CLO|Founder|Former|Chair|"
               r"Chairman|Chairwoman|Chairperson|General|Technoking|Director|Treasurer|Secretary|Head|Group|"
               r"Corporate|Interim|Acting|Co-|Managing|Principal|Global|Worldwide|Retired")
TITLE_START_RE = re.compile(rf"(?:(?<=[a-z.)])|(?<=\s))(?={TITLE_START})")


def split_name_title(cell):
    """Split 'Sundar PichaiChief Executive Officer,Alphabet' into name and title at the first title word."""
    c = norm_ws(FOOTNOTE_RE.sub("", ZW_RE.sub("", cell)))
    c = re.sub(r"\(\d+\)", "", c).strip()
    for m in TITLE_START_RE.finditer(c):
        if m.start() >= 3 and len(c[:m.start()].split()) >= 2 or (m.start() >= 3 and re.search(r"[a-z.][A-Z]", c[m.start()-1:m.start()+1])):
            name, title = c[:m.start()].strip(" ,"), c[m.start():].strip(" ,")
            return name, tidy_title(title)
    return c.strip(" ,"), ""


def tidy_title(t):
    t = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", t)
    return norm_ws(re.sub(r"[,;](?=\S)", lambda m: m.group(0) + " ", t)).strip(" ,;")


def is_title_only(cell):
    c = norm_ws(FOOTNOTE_RE.sub("", cell))
    return bool(re.match(rf"(?:{TITLE_START}|and\b|of\b|&)", c)) or c[:1].islower()


def _row_snippet(row):
    return norm_ws(" ".join(c for c in row if norm_ws(c)))


def extract_tables(run, t):
    from edgar.proxy import html_extractor as hx
    meta = json.loads((run / "meta" / f"{t}.json").read_text())
    tree = load_tree(meta["html"])
    pages = page_texts(tree); printed = printed_page_numbers(pages)
    base = dict(company=meta["company"], ticker=t, cik=meta["cik"], form=meta["form"],
                filing_date=meta["filing_date"], accession=meta["accession"], url=meta["url"])
    values, flags = [], []

    # Summary Compensation Table (Module 1)
    tbl = hx._find_section_table(tree, ["summary compensation table", "summary compensation"], [], hx._score_sct_table)
    sct_years = []
    if tbl is None:
        flags.append("Summary Compensation Table not located")
    else:
        unit = {1: "USD", 1000: "USD thousands", 1_000_000: "USD millions"}[hx._fee_table_unit(tbl)]
        pidx = element_page(tree, tbl); section = heading_before(tbl, ["summary compensation"]) or "Summary Compensation Table"
        grid, filled = hx._extract_table_grids(tbl)
        headers, rows, raw = split_rows(hx, grid, filled, header_keywords=["salary", "total", "year", "name"])
        cmap = hx._build_column_map(headers, rows, hx._classify_sct_column, min_columns=4)
        name_col = cmap.get("name", hx._first_text_column(rows)); year_col = cmap.get("year", -1)
        cur_name = cur_title = ""
        for row, raw_row in zip(rows, raw):
            cell = norm_ws(row[name_col]) if name_col < len(row) else ""
            if cell and not cell.startswith("(") and len(cell) > 2:
                if cur_name and is_title_only(cell):
                    cur_title = tidy_title(f"{cur_title} {cell}".strip())
                else:
                    name, title = split_name_title(cell)
                    if name and not any(k in name.lower() for k in ["total", "footnote", "note"]):
                        cur_name, cur_title = name, title
            year = None
            for c in (year_col, year_col + 1):
                if 0 <= c < len(row):
                    m = re.search(r"\b(20\d\d)\b", row[c])
                    if m: year = int(m.group(1)); break
            if not year or not cur_name:
                continue
            sct_years.append(year)
            snippet = _row_snippet(raw_row)
            for col in SCT_COLS:
                idx = cmap.get(col, -1)
                if idx < 0:
                    continue
                val, note = _clean_value(row[idx] if idx < len(row) else "")
                values.append(dict(base, module="1 SCT", table="sct", executive=cur_name, title=cur_title,
                                   year=year, element=SCT_LABELS[col], key=col, value=val, unit=unit,
                                   value_type="Reported", section=section, page=page_label(pidx, printed),
                                   page_index=pidx, snippet=snippet, notes=note))
        final_title = {}
        for v in values:
            if v["table"] == "sct" and len(v["title"]) >= len(final_title.get(v["executive"], "")):
                final_title[v["executive"]] = v["title"]
        for v in values:
            if v["table"] == "sct":
                v["title"] = final_title.get(v["executive"], v["title"])
        missing_cols = [c for c in SCT_COLS if c not in cmap]
        if missing_cols:
            flags.append("SCT columns not present in the table: " + ", ".join(SCT_LABELS[c] for c in missing_cols))

    fy = max(sct_years) if sct_years else None
    fye, fye_src = _fye(meta, fy) if fy else (None, "no SCT year")

    # Director Compensation (Module 9)
    dtbl = hx._find_section_table(tree, hx._DIR_COMP_HEADING_ANCHORS, hx._DIR_COMP_HEADING_REJECTS, hx._score_dir_comp_table)
    if dtbl is None:
        flags.append("Director compensation table not located (may be absent if no director was paid; check text)")
    else:
        unit = {1: "USD", 1000: "USD thousands", 1_000_000: "USD millions"}[hx._fee_table_unit(dtbl)]
        pidx = element_page(tree, dtbl); section = heading_before(dtbl, ["director compensation"]) or "Director Compensation"
        grid, filled = hx._extract_table_grids(dtbl)
        headers, rows, raw = split_rows(hx, grid, filled, header_keywords=["name", "fees", "stock", "award", "total", "retainer", "cash"])
        cmap = hx._build_column_map(headers, rows, hx._classify_dir_comp_column, min_columns=1)
        name_col = cmap.get("name", hx._first_text_column(rows))
        if "total" not in cmap:
            flags.append("Director table has no Total column; no total reported")
        for row, raw_row in zip(rows, raw):
            if name_col >= len(row):
                continue
            name = norm_ws(FOOTNOTE_RE.sub("", ZW_RE.sub("", row[name_col])))
            if len(name) < 2 or any(k in name.lower() for k in ["total", "footnote", "note"]) or not re.search(r"[A-Za-z]", name):
                continue
            cols = [c for c in DIR_COLS if c in cmap]
            if not any(norm_ws(row[cmap[c]]) for c in cols if cmap[c] < len(row)):
                continue
            snippet = _row_snippet(raw_row)
            for col in cols:
                val, note = _clean_value(row[cmap[col]] if cmap[col] < len(row) else "")
                values.append(dict(base, module="9 Director comp", table="director", executive=name,
                                   title="Director", year=fy, element=DIR_LABELS[col], key=col, value=val,
                                   unit=unit, value_type="Reported", section=section,
                                   page=page_label(pidx, printed), page_index=pidx, snippet=snippet, notes=note))

    if meta.get("later_proxy_filings"):
        flags.append("Proxy filings after this DEF 14A (check for corrections): " +
                     "; ".join(f"{r['form']} {r['filing_date']}" for r in meta["later_proxy_filings"]))
    for v in values:
        v["fy"], v["fye"], v["fye_source"] = fy, fye, fye_src
    (run / "values").mkdir(exist_ok=True)
    with open(run / "values" / f"{t}.jsonl", "w") as fh:
        for v in values:
            fh.write(json.dumps(v) + "\n")
    (run / "values" / f"{t}_flags.json").write_text(json.dumps(dict(fy=fy, fye=fye, fye_source=fye_src, flags=flags), indent=1))
    (run / "values" / f"{t}_pages.json").write_text(json.dumps(dict(pages=pages, printed=printed)))
    n_sct = sum(1 for v in values if v["table"] == "sct"); n_dir = sum(1 for v in values if v["table"] == "director")
    print(f"{t}: FY{fy} (FYE {fye}) SCT values {n_sct}, director values {n_dir}, flags {len(flags)}")


# ── pay ratio candidates (for the LLM step) ─────────────────────────

RATIO_RE = re.compile(r"(?i)\b(?:\d[\d,]*(?:\.\d+)?\s*-?\s*(?:to|:)\s*-?\s*1|1\s*-?\s*(?:to|:)\s*-?\s*\d[\d,]*)\b")


def cmd_ratio(run, t):
    """Write short pay-ratio passages (with page numbers) and a JSON template for the LLM step."""
    meta = json.loads((run / "meta" / f"{t}.json").read_text())
    pg = json.loads((run / "values" / f"{t}_pages.json").read_text())
    info = json.loads((run / "values" / f"{t}_flags.json").read_text())
    pages, printed = pg["pages"], pg["printed"]
    out = [f"# Pay-ratio passages: {t} {meta['form']} filed {meta['filing_date']} (FY{info['fy']})", ""]
    n = 0
    for i, p in enumerate(pages):
        joined = p + " " + (pages[i + 1][:1500] if i + 1 < len(pages) else "")
        for m in re.finditer(r"(?i)median", p):
            win = joined[max(0, m.start() - 900): m.start() + 1400]
            if re.search(r"\$\s?[\d,]{5,}", win) and RATIO_RE.search(win) and re.search(r"(?i)ratio", win):
                n += 1
                out += [f"## Passage {n}: page_index {i + 1} (printed page {page_label(i + 1, printed)})", "", win, ""]
                break
        if n >= 3:
            break
    if not n:
        out.append("No passage found with 'median' + a dollar amount + 'N to 1'. Search the filing text manually.")
    base = dict(company=meta["company"], ticker=t, cik=meta["cik"], form=meta["form"],
                filing_date=meta["filing_date"], accession=meta["accession"], url=meta["url"],
                module="7 Pay ratio", table="pay_ratio", year=info["fy"], fy=info["fy"], fye=info["fye"],
                value_type="Reported", section="", page_index=None, snippet="", notes="")
    tmpl = [dict(base, key="ceo_total", element="CEO annual total compensation (pay ratio disclosure)",
                 executive="", title="", value="", unit="USD"),
            dict(base, key="median_total", element="Median employee annual total compensation",
                 executive="Median employee", title="", value="", unit="USD"),
            dict(base, key="ratio", element="CEO pay ratio", executive="", title="", value="", unit="ratio")]
    (run / "llm").mkdir(exist_ok=True)
    (run / "llm" / f"{t}_ratio_candidates.md").write_text("\n".join(out))
    (run / "llm" / f"{t}_pay_ratio.template.json").write_text(json.dumps(tmpl, indent=1))
    print(f"{t}: {n} passage(s) -> llm/{t}_ratio_candidates.md, template llm/{t}_pay_ratio.template.json")


# ── CD&A excerpt (Modules 2 and 3, LLM step) ───────────────────────

def cmd_cdna(run, t):
    """Write the CD&A pages (through 3 pages past the SCT) with page markers, plus a base record."""
    meta = json.loads((run / "meta" / f"{t}.json").read_text())
    pg = json.loads((run / "values" / f"{t}_pages.json").read_text())
    info = json.loads((run / "values" / f"{t}_flags.json").read_text())
    pages, printed = pg["pages"], pg["printed"]
    vals = [json.loads(l) for l in open(run / "values" / f"{t}.jsonl")]
    sct = [v for v in vals if v["table"] == "sct"]
    if not sct:
        sys.exit(f"{t}: no SCT extracted; run extract first")
    sct_page = sct[0]["page_index"]
    hits = [i + 1 for i, p in enumerate(pages) if re.search(r"(?i)compensation discussion (?:and|&) analysis", p)]
    start = next((h for h in hits if sct_page - 35 <= h < sct_page), max(1, sct_page - 25))
    end = min(len(pages), sct_page + 3)
    neos = []
    for v in sct:
        if v["year"] == info["fy"] and (v["executive"], v["title"]) not in neos:
            neos.append((v["executive"], v["title"]))
    out = [f"# CD&A excerpt: {t} {meta['company']} {meta['form']} filed {meta['filing_date']} (FY{info['fy']}, FYE {info['fye']})",
           f"HTML pages {start}-{end} of {len(pages)}. Cite page_index from the markers.",
           "NEOs (as in the SCT): " + "; ".join(f"{n} ({ti})" for n, ti in neos), ""]
    for i in range(start, end + 1):
        out += [f"=== page_index {i} (printed page {page_label(i, printed)}) ===", pages[i - 1], ""]
    base = dict(company=meta["company"], ticker=t, cik=meta["cik"], form=meta["form"],
                filing_date=meta["filing_date"], accession=meta["accession"], url=meta["url"],
                table="cdna", year=info["fy"], fy=info["fy"], fye=info["fye"])
    (run / "llm").mkdir(exist_ok=True)
    (run / "llm" / f"{t}_cdna.md").write_text("\n".join(out))
    (run / "llm" / f"{t}_m2m3.base.json").write_text(json.dumps(dict(base=base, neos=neos), indent=1))
    print(f"{t}: CD&A pages {start}-{end} ({sum(len(pages[i - 1]) for i in range(start, end + 1)):,} chars) -> llm/{t}_cdna.md")


# ── verification sample (fresh-context verifier) ───────────────────

VERIFY_PRIORITY = ["ai_target_pct", "ai_final_payout", "ai_metric_weight", "ai_formulaic_pct", "ai_max_pct",
                   "psu_range", "psu_metric_weight", "lti_target_usd", "psu_comparator", "psu_cycle_payout",
                   "lti_one_time", "ai_discretion", "lti_mix", "lti_vesting", "ai_program"]


def cmd_verify_batch(run, t, n=8):
    """Pick up to n load-bearing LLM values for T and write them, with the full cited page, for a verifier."""
    lf = run / "llm" / f"{t}_m2m3.json"
    if not lf.exists():
        return print(f"{t}: no m2m3 file")
    pg = json.loads((run / "values" / f"{t}_pages.json").read_text())
    vals = json.loads(lf.read_text())
    picked, seen = [], set()
    for key in VERIFY_PRIORITY:
        for i, v in enumerate(vals):
            if v.get("key") == key and v.get("value") and (key, v.get("executive")) not in seen and len(picked) < n:
                picked.append(i); seen.add((key, v.get("executive")))
                break
    batch = []
    for i in picked:
        v = vals[i]; idx = v.get("page_index")
        batch.append(dict(vid=f"{t}_m2m3:{i}", company=v["company"], fiscal_year=v["fy"], fye=v["fye"],
                          executive=v["executive"], element=v["element"], value=v["value"], unit=v["unit"],
                          value_type=v["value_type"], page_index=idx,
                          page_text=pg["pages"][idx - 1] if idx else "",
                          next_page_start=pg["pages"][idx][:1500] if idx and idx < len(pg["pages"]) else ""))
    (run / "verify").mkdir(exist_ok=True)
    (run / "verify" / f"{t}_batch.json").write_text(json.dumps(batch, indent=1, ensure_ascii=False))
    print(f"{t}: {len(batch)} values -> verify/{t}_batch.json")


# ── supplements screen ──────────────────────────────────────────────

SUPP_TERMS = ["summary compensation table", "pay ratio", "director compensation", "correct", "erratum",
              "inadvertent", "amend", "supplement to the proxy", "restate"]


def cmd_supplements(run, t):
    """Fetch proxy filings made after the DEF 14A and record which compensation terms each one mentions."""
    _edgar()
    from edgar import Company
    meta = json.loads((run / "meta" / f"{t}.json").read_text())
    later = meta.get("later_proxy_filings", [])
    accs = {r["accession_number"] for r in later}
    res = []
    if accs:
        for f in Company(t).get_filings(form=["DEFA14A", "DEFR14A", "PRE 14A"]):
            if f.accession_no not in accs:
                continue
            txt = norm_ws(f.text() or "").lower()
            hits = {k: txt.count(k) for k in SUPP_TERMS if k in txt}
            res.append(dict(form=f.form, filing_date=str(f.filing_date), accession=f.accession_no,
                            url=f.document.url, chars=len(txt), hits=hits,
                            needs_review=any(k in hits for k in ["summary compensation table", "pay ratio",
                                                                  "director compensation", "erratum", "restate"])))
    meta["supplements_screen"] = res
    (run / "meta" / f"{t}.json").write_text(json.dumps(meta, indent=1))
    rv = [r for r in res if r["needs_review"]]
    print(f"{t}: {len(res)} later proxy filing(s) screened, {len(rv)} mention comp tables/corrections"
          + "".join(f"\n   {r['form']} {r['filing_date']} {r['hits']} {r['url']}" for r in rv))


# ── standard table ───────────────────────────────────────────────────

def cmd_table(run):
    """Merge values + LLM values (with check results) into the standard table, flags.md and sources.md."""
    checks = {}
    cpath = run / "out" / "checks.json"
    if not cpath.exists():
        sys.exit("run check_values.py first")
    for c in json.loads(cpath.read_text()):
        checks[(c["ticker"], c["vid"])] = c
    rows = []
    for vf in sorted((run / "values").glob("*.jsonl")):
        vals = [json.loads(l) for l in open(vf)]
        rows += [(v, f"v{i}") for i, v in enumerate(vals)]
        # SCT columns the company omitted: one explicit row per executive-year
        seen = {}
        for v in vals:
            if v["table"] == "sct":
                seen.setdefault((v["executive"], v["year"]), (v, set()))[1].add(v["key"])
        for (ex, yr), (v0, keys) in seen.items():
            for col in SCT_COLS:
                if col not in keys:
                    rows.append((dict(v0, key=col, element=SCT_LABELS[col], value="", snippet="",
                                      notes="column not presented in the SCT (SEC rules allow omitting a column with no amounts)"), None))
    if (run / "llm").exists():
        for lf in sorted((run / "llm").glob("*.json")):
            if not lf.name.endswith((".template.json", ".base.json")):
                rows += [(v, f"{lf.stem}:{i}") for i, v in enumerate(json.loads(lf.read_text()))]
    verdicts = {}
    for vf in sorted((run / "verify").glob("*_verdicts.json")) if (run / "verify").exists() else []:
        for d in json.loads(vf.read_text()):
            verdicts[d["vid"]] = d
    order = {"1 SCT": 0, "2 Annual incentive": 1, "3 LTI": 2, "7 Pay ratio": 3, "9 Director comp": 4}
    rows.sort(key=lambda r: (r[0]["ticker"], order.get(r[0]["module"], 9)))
    (run / "out").mkdir(exist_ok=True)
    n_fail = 0
    with open(run / "out" / "standard_table.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(STD_COLUMNS)
        for v, vid in rows:
            c = checks.get((v["ticker"], vid), {"ok": True, "flags": []}) if vid else {"ok": True, "flags": []}
            n_fail += not c["ok"]
            notes = [n for n in [v.get("notes", ""), *c["flags"]] if n]
            if not c["ok"]:
                notes.insert(0, "CHECK FAILED")
            vd = verdicts.get(vid)
            if vd:
                notes.append("verified by fresh agent" if vd["verdict"] == "correct" else
                             f"verifier: {vd['verdict']}{' (fix applied)' if vd.get('applied') else ''}: {vd.get('fix', '')}")
            if v.get("year") and v.get("fy") and v["year"] != v["fy"]:
                notes.insert(0, f"prior-year value shown in the FY{v['fy']} proxy")
            value = v["value"] if v.get("value") != "" else (v.get("not_disclosed_label") or "Not disclosed")
            yr = v.get("year") or v.get("fy")
            fy_label = f"FY{yr}" + (f" ({v['fye']})" if v.get("fye") and yr == v.get("fy") else "")
            w.writerow([v["company"], v["ticker"], v["cik"], fy_label, v.get("executive", ""), v.get("title", ""),
                        v["module"], v["element"], value, v["unit"], v["value_type"], v["form"], v["filing_date"],
                        v["section"], v.get("page", ""), v["url"], "; ".join(notes)])
    # flags.md and sources.md
    fl = ["# Flags for review", ""]
    src = ["# Sources", "", "| Ticker | Form | Filing date | Used for | URL |", "|---|---|---|---|---|"]
    for mf in sorted((run / "meta").glob("*.json")):
        m = json.loads(mf.read_text()); t = m["ticker"]
        info = json.loads((run / "values" / f"{t}_flags.json").read_text())
        src.append(f"| {t} | {m['form']} | {m['filing_date']} | Modules 1, 7 (pay ratio), 9 | {m['url']} |")
        tk = next((r for r in m.get("tenk_periods", []) if r.get("reportDate") == info.get("fye")), None)
        if tk:
            acc = tk["accession_number"]
            src.append(f"| {t} | 10-K | {tk['filing_date']} | fiscal year-end date ({tk['reportDate']}) | "
                       f"https://www.sec.gov/Archives/edgar/data/{m['cik']}/{acc.replace('-', '')}/{acc}-index.html |")
        items = [x for x in info["flags"] if not x.startswith("Proxy filings after")]
        scr = m.get("supplements_screen")
        if scr is None and m.get("later_proxy_filings"):
            items.append(f"{len(m['later_proxy_filings'])} later proxy filing(s) not screened (run: supplements)")
        for r in scr or []:
            if r["needs_review"]:
                items.append(f"{r['form']} {r['filing_date']} mentions {', '.join(r['hits'])}: review for corrections ({r['url']})")
        reviews = json.loads((run / "reviews.json").read_text()) if (run / "reviews.json").exists() else {}
        items += [f"REVIEWED: {x}" for x in reviews.get(t, [])]
        ri = json.loads((run / "review_items.json").read_text()) if (run / "review_items.json").exists() else {}
        items += [f"FOR REVIEW: {x}" for x in ri.get(t, [])]
        if scr:
            items.append(f"later proxy filings screened: {len(scr)}; needing review: {sum(r['needs_review'] for r in scr)}")
        if not info.get("fye"):
            items.append("fiscal year-end date not determined")
        if not (run / "llm" / f"{t}_pay_ratio.json").exists():
            items.append("pay ratio not extracted (LLM step not run)")
        vflags = {}
        for c in checks.values():
            if c["ticker"] == t:
                for f in c["flags"]:
                    vflags[f] = vflags.get(f, 0) + 1
        for vid, vd in verdicts.items():
            if vid.startswith(f"{t}_") and vd["verdict"] != "correct":
                items.append(f"verifier {vd['verdict']}{' (fix applied)' if vd.get('applied') else ''} on {vid}: {vd.get('fix', '')}")
        nv = [vd for vid, vd in verdicts.items() if vid.startswith(f"{t}_")]
        if nv:
            items.append(f"fresh-agent verification: {sum(v['verdict'] == 'correct' for v in nv)}/{len(nv)} sampled values correct")
        fl.append(f"## {t} ({m['company']}), FY{info.get('fy')}")
        fl += [f"- {x}" for x in items] + [f"- {f} ({n} value{'s' if n > 1 else ''})" for f, n in vflags.items()]
        if not items and not vflags:
            fl.append("- none")
        fl.append("")
    (run / "out" / "flags.md").write_text("\n".join(fl))
    (run / "out" / "sources.md").write_text("\n".join(src) + "\n")
    print(f"wrote out/standard_table.csv ({len(rows)} rows, {n_fail} failed checks), out/flags.md, out/sources.md")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["fetch", "extract", "supplements", "ratio", "cdna", "verify-batch", "table"])
    ap.add_argument("run"); ap.add_argument("tickers", nargs="*")
    a = ap.parse_args(); run = Path(a.run)
    tickers = [t.upper() for t in a.tickers] or sorted(p.stem for p in (run / "meta").glob("*.json"))
    if a.cmd == "fetch":
        cmd_fetch(run, tickers)
    elif a.cmd == "extract":
        for t in tickers: extract_tables(run, t)
    elif a.cmd == "supplements":
        for t in tickers: cmd_supplements(run, t)
    elif a.cmd == "verify-batch":
        for t in tickers: cmd_verify_batch(run, t)
    elif a.cmd == "cdna":
        for t in tickers: cmd_cdna(run, t)
    elif a.cmd == "ratio":
        for t in tickers: cmd_ratio(run, t)
    else:
        cmd_table(run)


if __name__ == "__main__":
    main()

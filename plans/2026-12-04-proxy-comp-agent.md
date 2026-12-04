# Plan (draft): a Claude Code proxy compensation agent

Status: DRAFT, written while the repo research
(`research/2026-12-04-proxy-comp-extraction-repos/`) is still running. Sections marked
**[pending findings]** get decided from that report; nothing here assumes its results.

## 1. Goal
`/proxy-comp <tickers> [fiscal years] [modules] [scope]` returns the standard output table
(one row per company × FY × executive × data element, every value cited) plus sources and
flags, following the "Proxy Compensation Research Agent" instructions (Modules 1–10).

## 2. Design principles (from this repo's rules and the agent spec)
1. **Scripts for everything mechanical, the model only for judgment.** Fetching, finding
   sections, parsing tables, sums, citation checks: deterministic Python. The model reads
   narrative (CD&A, footnotes, agreements) and makes calls a script can't.
2. **A value without a verbatim span is not a value.** Every extracted value carries the exact
   text snippet and its location in the cached filing. A script checks that the snippet exists
   and the value appears in it, the same idea as `check_quotes.py` in `/research`.
3. **Verification by a fresh agent** that never sees the extraction reasoning, only the value,
   the cited span and the criteria.
4. **One writer per output.** Parallel extractors write per-company files; one step merges.
5. **Cheap where possible.** Bulk fetches and QC run on scripts or `haiku-runner`; Sonnet for
   extraction; the main session for design and flags.

## 3. Pipeline
| Step | What | How | Module(s) |
|---|---|---|---|
| 1 Resolve | ticker/name → CIK, entity, name changes | script: `company_tickers.json`, submissions API | all |
| 2 Select filings | DEF 14A for FY; DEFA14A/DEFR14A; PRE 14A fallback; 10-K/A Item 11; 8-K 5.02/5.07 since last proxy | script: submissions API, form filter, date rules | all |
| 3 Fetch + cache | primary doc + XBRL instance, cached, gitignored | script: SEC fair-access user agent, <10 req/s | all |
| 4 Segment | HTML → text with page numbers and section anchors; find TOC sections | script | all |
| 5a Structured | Inline XBRL `ecd:` facts (PvP; others only where tagged) | script | 7 (+ cross-check) |
| 5b Tables | locate and parse SCT, director comp, GPBA, OEA, option exercises, pension, NQDC, termination tables | script, LLM fallback for odd layouts | 1, 4, 5, 6, 9 |
| 5c Narrative | CD&A incentive design, LTI design, peer group, policies, 8-K terms | Sonnet extractor with fixed schema, quoting spans | 2, 3, 6, 8, 10 |
| 6 QC | SCT row sums, year column = FY, NEO list consistent, units, every value cited | script | all |
| 7 Verify | span check (script) then fresh-context verifier on a sample + all flagged rows | script + agent | all |
| 8 Output | merge to CSV/markdown table, sources list, flags | script + main session for flags | all |

## 4. Repo layout (proposed)
```
.claude/skills/proxy-comp/SKILL.md        procedure: inputs/defaults → steps 1–8
.claude/skills/proxy-comp/scripts/
  edgar.py          resolve CIK, list/select filings, fetch with cache and rate limit
  segment.py        HTML → page-numbered text + section index (JSON)
  tables.py         find + parse comp tables (multi-row headers, footnote markers, units)
  ecd_xbrl.py       read ecd: facts from the Inline XBRL instance
  qc.py             sums, year, NEO list, citation completeness
  check_values.py   every value's snippet exists in the cache and contains the value
  to_table.py       merge per-company JSON → standard output table (CSV)
.claude/agents/comp-extractor.md   one company-year, given section files + schema; Sonnet
.claude/agents/comp-verifier.md    fresh context; value + span + criteria → verdict
templates/comp-output.csv          standard output table header
tests/golden/                      hand-checked filings + expected rows
proxy/<YYYY-MM-DD>-<slug>/         one folder per run (filings/ cache gitignored)
```

## 5. Data contract (per value, JSON)
`company, ticker, cik, fy, fye_date, executive, title, module, element, value, unit,
value_type (Reported|Target|Actual|Calculated), form, filing_date, accession, section,
page, url, snippet, char_start, flags[]`. Calculated values add `formula` and `inputs[]`.

## 6. Testing
- Golden set: 5–10 company-years chosen for awkward cases (FY not calendar, departed NEO,
  co-CEOs, smaller reporting company, amended proxy, 10-K Item 11 instead of proxy).
  Expected rows hand-checked against the filing. `qc.py` + `check_values.py` + a diff
  against gold run in CI. **[pending findings: any public labelled data to add]**
- `/codify` the fetch/segment/table steps once they repeat; `claude-run` for unattended batches.

## 7. Decisions open
| Decision | Options | Default if research is silent |
|---|---|---|
| EDGAR access | own stdlib scripts / edgartools / an existing MCP server | own stdlib scripts (repo rule: stdlib only); revisit if a library clearly wins **[pending findings]** |
| Table parsing | stdlib `html.parser` / pandas.read_html / LLM-only | stdlib parser + LLM fallback **[pending findings]** |
| Narrative extraction prompts/schemas | write our own / adapt a repo's | adapt the best one found, with license check **[pending findings]** |
| PvP source | XBRL first, HTML cross-check | XBRL first (confirm tag coverage in findings) |
| Scale | ad hoc few tickers / batch of hundreds | few tickers first; batch via `claude-run` later |

## 8. Needed from the user
- A contact string for the SEC user agent (e.g. "Name email"). SEC fair-access requires one;
  it will be read from an env var, never committed.
- Whether the "stdlib only" script rule holds for this tool, or third-party packages
  (e.g. edgartools, lxml) are allowed.
- 5–10 tickers for the golden set, if you have ones you know well.

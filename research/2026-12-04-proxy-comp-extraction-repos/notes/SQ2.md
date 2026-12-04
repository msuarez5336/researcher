# SQ2 notes (as of 2026-12-04)

## Answer
No EDGAR MCP server or library found exposes proxy comp tables (SCT, CD&A, director comp, pensions, CIC) as a tool. The best structured route is edgartools `ProxyStatement`, which reads XBRL ECD/PvP tags (CEO and avg-NEO pay, TSR, peer TSR, net income) and has a skill plus local MCP server. Everything else in the SCT is raw-HTML work: the rule-based scrapers found are small repos, mostly 0-2 stars, that use the same pattern (find the heading or keyword-score tables, read_html or bs4, strip footnotes). None returns page numbers. Only OpenBB's helper uses TOC page numbers/anchors, and only for locating a section.

## Repo table
(stars as of search 2026-12-04; "n/a" = gh metadata access refused, 403)
| repo | what | method | stars | last push | license | lang | tests | verdict |
|---|---|---|---|---|---|---|---|---|
| dgunning/edgartools | https://github.com/dgunning/edgartools; DEF14A ProxyStatement (ECD/PvP XBRL), 8-K items, skill, local MCP, 10-K sections | XBRL parsing, typed dataclasses; no SCT HTML parser | 2907 | 2026-12-03 | MIT | Py | not checked | REUSE (PvP, 8-K, fetch) [SQ2-1..6] |
| stefanoamorelli/sec-edgar-mcp | https://github.com/stefanoamorelli/sec-edgar-mcp; 20+ tools, generic filing content/8-K/Form 4/XBRL | `get_filing_content` offset paging; sections only 10-K/10-Q; DEF 14A just a hint | 393 | 2026-11-01 | AGPL-3.0 | Py | not checked | copy idea (AGPL, no comp tools) [SQ2-7..10] |
| sareegpt/edgartools-mcp, dynamicdeploy/edgartools-mcpserver, cyanheads/secedgar-mcp-server, LuisRincon23/SEC-MCP, flothjl/edgar-sec-mcp, bxxd/mcp-edgar-ux (files not tokens), MidasAI/finvector-mcp (claims cites filing, hosted) | other EDGAR MCPs | README-level only, not read | 1-20 | 2025-04 to 2026-12 | mixed | Py/TS | - | skip (not inspected, no proxy-specific evidence) |
| OpenBB-finance/OpenBB (openbb_sec) | https://github.com/OpenBB-finance/OpenBB; `summary_compensation_table(html)` -> markdown, beneficial owners, management table; TOC page/anchor logic | bs4, predicate on table text, `convert_table` to markdown | n/a (gh 403) | n/a | n/a (AGPL assumed, not verified) | Py | not checked | copy idea [SQ2-15,16] |
| rmallorybpc/external-hire-premium | scripts/edgar_comp_extraction.py; CEO SCT salary/total with accession | `pd.read_html`, keyword score, header-row flatten, `_money` strips footnotes | 0 | 2026-06-24 | none | Py | no | copy idea [SQ2-11..13] |
| samchatterley/investor-bot | data/proxy_comp.py; NEO totals from latest DEF 14A, with cache and EDGAR sleep | bs4; scan text nodes for heading, skip TOC hits | 2 | 2026-07-27 | none | Py | has coverage pragmas, so likely yes | copy idea [SQ2-14] |
| TanyaMatanda/deep-tech-2026-report | collectors/extract_comp_components(_v2).py | heading + 100KB window, header-keyword scoring >=6 | 0 | 2026-01-02 | NOASSERTION | Py | no | copy idea [SQ2-17] |
| deedy/edgar | parse_exec_compensation.py: heading detection + OpenAI | hybrid LLM (SQ1 lane) | 106 | 2025-01-01 | none | Py | no | SQ1 |
| Luke-Bradford/eBull | sec_def14a.py: beneficial-ownership table only, rule-based | heading locator + header scoring, returns fewer rows when ambiguous | 0 | 2026-12-04 | n/a | Py | unknown | copy idea (table-scoring design; not comp) [SQ2-20] |
| noho/dayu-agent | dayu/fins/processors/bs_def14a_processor.py (found by code search, not read) | unknown | 505 | 2026-05-05 | Apache-2.0 | Py | unknown | CHECK next (finance agent with DEF14A processor) |
| ajwalsh08/def14a-parser, pierpierpy/Execcomp-AI (VLM), ziqixu22/sec-def14a-compensation-intelligence | LLM/VLM comp extraction | not read | 0-11 | 2026 | MIT/Apache | | | SQ1 |
| SEC-API-io/sec-api-python | https://github.com/SEC-API-io/sec-api-python; SDK for paid sec-api.io (needs key; out of scope as paid) | | 325 | 2026-04-13 | MIT | Py | | skip |
| hc938456/edgartools | "AI Skill ... local evidence search" | not read | 3 | 2026-08-13 | MIT | Py | | skip unless needed |
| rsljr/edgarParser | notebook get_exectuvive_compensation.ipynb | not read | ? | ? | | | | unchecked |
No repo with a name or description matching "DEF 14A MCP" exists (the search for it returned zero). Stale: RayHulala/DEF14A-Filling (2016), shrutisk91/textmining_DEF14A (2017), andrewtplatt/SNP500_DEF14A_Tracker (2022), deedy/edgar (2025-01). No outdated LLM model names seen in the read files.

## Findings
- [E] edgartools proxy = XBRL ECD/PvP only (PEO total/actually-paid, NEO avg, TSR, peer TSR, net income, selected measure); SRC/EGC filers lack it; the docs say to parse HTML for other comp data. SQ2-1..4
- [E] edgartools has skill + local MCP + 8-K item typed objects. SQ2-5,6
- [E] sec-edgar-mcp: no comp tools; get_filing_sections 10-K/10-Q only; content paged by char offset (no pages/anchors). SQ2-7..9
- [E] Rule-based SCT locating, shared pattern: (1) heading text node then next table, skipping TOC (SQ2-14); (2) table-text predicate (SQ2-15); (3) read_html + keyword score (SQ2-11); (4) header-keyword score threshold (SQ2-17). Footnote handling is only stripping "(n)" from numbers (SQ2-12). Multi-row headers: flatten columns into a synthetic row, then find the row containing salary and total (SQ2-11,12).
- [E] Citation support: none return PDF page numbers. Provenance is the accession number only (SQ2-12); OpenBB reads TOC page numbers/anchors to find sections (SQ2-16). Sketch: a citation would need the accession + a table index or DOM anchor, which an agent has to build.
- [O] Units/"in thousands" handling and director comp table, pensions, CIC, CD&A: not seen in any rule-based scraper read. Only SCT (and ownership) is covered.

## Conflicts
- eBull and OpenBB fail on ambiguity differently: eBull returns nothing when unsure, OpenBB returns the first predicate match. First-match with a strict predicate risks picking the wrong table, for example a TOC mention or a second-year SCT.
- The hire-premium README says the EDGAR route is "free and authoritative" while admitting it is "slower and messier" (self-report).

## Not found
- Any MCP/tool exposing DEF 14A comp tables, director comp, pension, CIC. Any LangChain/LlamaIndex SEC loader for proxy (not searched beyond the GitHub repo searches; not covered). sec-api python sections extractor for DEF 14A (paid, not checked). sec-parsers, secedgar, sec-edgar-downloader not examined (budget).
- Tests for most scraper repos (not checked).

## Blocked
- gh api returned HTTP 403 "GitHub access to this repository is not enabled" for direct repo reads of Luke-Bradford/eBull, rmallorybpc/external-hire-premium, dgunning/edgartools (readme endpoint), OpenBB, deedy (metadata) and others, and for repo: qualifier searches on OpenBB. Raw files via raw.githubusercontent.com via fetch_page worked, except dartlab proxyParse.py (404 on guessed path, unreachable). So license/stars for a few repos are n/a.
- The repo sec_def14a.py fetched from eBull is a 248KB file; I only read its header docstring.

## Search log
1. gh repo search x4 (sec edgar mcp; edgar mcp server; DEF 14A proxy mcp; summary compensation table) + code search "Summary Compensation Table read_html": many new sources (search; "DEF 14A proxy mcp" = 0 results, disconfirm-style)
2. gh repo search x4 (edgartools; proxy statement executive compensation; def14a; sec-api python): ~10 new
3. gh code search sec-edgar-mcp "14A", compensation; edgartools ProxyStatement: confirmed files
4. code search "Summary Compensation Table" BeautifulSoup: 5 new repos (OpenBB, dartlab, dayu-agent, deedy, investor-bot, Tanya)
5. fetch_page x3 batches: 10 pages cached
6. repo metadata lookups: partial (403)
Budget used: about 14 of 20.

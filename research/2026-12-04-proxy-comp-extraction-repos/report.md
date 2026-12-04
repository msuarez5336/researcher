# How people use agents and LLMs to extract proxy compensation data: public repos

*Research run `research/2026-12-04-proxy-comp-extraction-repos/` · as of 2026-12-04 · tier: STANDARD*

Tags: [E] evidence (documented outcome or measured result) · [O] opinion or self-description ·
✓ verified against the original by a fresh-context verifier · ~ read only via a summary or snippet.
Claim ids (C1–C10) point to `verdicts/`. Evidence ids (SQ1-…, LEAD-…) point to `evidence/`.

## Top findings

1. **The field is thin. No public repo covers more than a sliver of the 10 modules.** GitHub
   repo search for LLM plus DEF 14A/SCT terms returned about 10 repos, nearly all with ≤15 stars.
   A "DEF 14A MCP" repo search returned zero. Hugging Face searches for "proxy statement",
   "executive compensation", "pay versus performance" and "compensation table" returned zero
   datasets, models or Spaces (`notes/SQ1.md`, `notes/SQ2.md`, `notes/SQ3.md`). [E]
   No repo extracts CD&A incentive design, termination/CIC, director comp or 8-K 5.02 terms
   with an LLM.
2. **edgartools is the strongest building block by far, and covers more than its docs say.**
   Its `ProxyStatement` reads PvP from the XBRL ECD tags, and its current code also extracts
   the per-NEO Summary Compensation Table (all eight SCT columns plus total), director
   compensation, CEO pay ratio, beneficial ownership and voting proposals from the HTML with
   lxml/regex heuristics (✓ C1 as corrected, LEAD-5–7). Its `ProxyStatement.md` doc still says
   HTML is only for filings without XBRL, so it understates this. Smaller reporting/EGC filers
   may lack the XBRL data (SQ2-2). MIT, 2,907 stars, pushed 2026-12-03; ships an agent skill, a
   local MCP server and typed 8-K item objects (SQ2-5, SQ2-6). [E] No accuracy figures for the
   SCT extractor were found; its code cites a 20-company evaluation (90% on proposals only,
   self-reported, LEAD-8).
3. **Existing EDGAR MCP servers give an agent raw text, not compensation.** sec-edgar-mcp
   (AGPL-3.0, 393 stars) has no proxy/comp tool and pages DEF 14A by character offset, with no
   page numbers (C2, SQ2-7–9). [E]
4. **Three LLM patterns are worth copying, each from a different small repo:**
   - *Constrained JSON for the SCT* (Execcomp-AI, Apache-2.0): VLM table classifier into 10 table
     types, then extraction at temperature 0 with `guided_json` against a Pydantic schema, keeping
     page index and bbox per table (C3, SQ1-3–7).
   - *Quote-checked citations* (pennant-proxy-harness): the model returns value + chunk id +
     verbatim quote + fiscal year, and code checks that the quote is in the chunk and the value
     is in the quote, allowing for thousands/millions (C4, SQ1-18–19).
   - *Agent skill with parallel workers* (DEF-14A-Extraction): a Codex/Claude skill fans out
     workers over chunks of filings and merges after schema validation; its SCT plan says a
     reconciling total is not proof of a correct row (C7, SQ1-15–17).
5. **The best-maintained "comp" code avoids LLMs for numbers.** edgartools' extractors are
   lxml/regex (LEAD-5). FinRobot (8,515 stars) fills CEO total comp and pay ratio with regexes
   over edgartools payloads ("No LLM touches these numbers"): it takes the CEO total from the
   pay-ratio disclosure first, then the SCT, and skips "target" pay mentioned in DEF 14A prose
   (✓ C5 as corrected, LEAD-1–2). [E] Rule-based SCT scrapers all use the same recipe: find the heading, skip
   TOC hits, score tables by header keywords, flatten multi-row headers, strip "(n)" footnote
   markers (SQ2-11–17, SQ1-10). [E]
6. **There is little labelled data to test against.** The only comp-specific assets on Hugging
   Face are one author's: a 109,087-filing raw DEF 14A corpus ending in 2022 (C9) and a
   work-in-progress SCT extraction dataset the authors say contains misclassified and duplicate
   tables (C8). The one paper with accuracy figures covers CEO pay ratio only: GPT-4o-mini with
   RAG, ~10,000 proxies, "human-level accuracy", under US$10 (C10). [E, self-reported]

## What the repos do, by approach

### A. Structured data (XBRL ECD)
- edgartools `ProxyStatement`: PEO SCT total and compensation actually paid, NEO averages, TSR,
  peer TSR, net income, company-selected measure, most important measures, insider trading
  policy flag, per fiscal year (SQ2-1, SQ2-4). ✓ (C1)
- Nothing found that reads other ECD tags (clawback, insider trading policy, option-grant timing)
  into a comp dataset. Not searched in depth: this run was repos only.

### B. Rule-based table parsing (no LLM)
| Repo | Table finding | Notes |
|---|---|---|
| **dgunning/edgartools** (2,907 stars) | every heading match is a candidate; best-scoring table after any of them wins; lxml DOM | SCT (8 columns + total, per NEO-year), director comp, ownership; pay ratio by regex skipping TOC hits; strips footnote superscripts glued to numbers (LEAD-5–9) |
| OpenBB SEC provider | first table whose text contains salary, total, stock award, principal position, year; returns markdown | uses TOC page numbers/anchors only to find the section (SQ2-15, SQ2-16) |
| samchatterley/investor-bot | text nodes matching "Summary Compensation Table", skip TOC hits, take next `<table>` | SQ2-14 |
| rmallorybpc/external-hire-premium | `pandas.read_html` + keyword scoring; flattens MultiIndex headers; strips "(6)" markers; keeps accession | SQ2-11, SQ2-12 |
| TanyaMatanda/deep-tech-2026-report | 100 KB after heading, header-keyword score ≥ 6 | SQ2-17 |
| ziqixu22/sec-def14a-compensation-intelligence | header detection; approves rows by component-total reconciliation; per-row URL, accession, raw row text | SQ1-12, SQ1-13 |
| noho/dayu-agent (505 stars) | BeautifulSoup DEF 14A sectioniser: keyword markers incl. Item 402 headings (CD&A, SCT, Director Compensation), TOC detection | LEAD-3, LEAD-4 |
| FinRobot | regex SCT total + pay-ratio sentence parsing | C5 |

Units ("in thousands") handling was not seen in these scrapers (pennant-proxy-harness's citation
check handles it), and none returns page numbers usable for citations (`notes/SQ2.md`; edgartools'
row entries carry no location field, LEAD-6).

### C. LLM and agent extraction
| Repo | Model / framework | Scope | Validation | Citation |
|---|---|---|---|---|
| pierpierpy/Execcomp-AI | MinerU PDF tables → Qwen3-VL-32B classify + extract, vLLM guided JSON | SCT only (classifies 10 table types) | Pydantic validation; no row-sum check seen | page index + bbox per table |
| ajwalsh08/def14a-parser | local Ollama (qwen2.5:7b); model answers in pipe-delimited rows, parsed to JSON in code; plus governance Q&A | CEO salary and total; board size, independence, auditor, say-on-pay % | only nulls total when salary > total | none |
| dchen024/pennant-proxy-harness | Voyage embeddings + vector retrieval, LLM answers per fact | proxy-voting facts, not comp | quote-in-chunk and value-in-quote checks; errors attributed to parse, retrieval, extraction or citation | chunk id + verbatim quote + bbox |
| sepehrbeygi/DEF-14A-Extraction | Codex/Claude skill, 20 parallel workers, gpt-5.4 | SCT, outstanding equity awards, beneficial ownership | schema validation at merge; footnote reading; "don't trust a reconciling total" | source filing URL + llm_confidence per row |
| jfimbett/RA-Crew | CrewAI multi-agent (retriever, cleaner, extractor, calculator, validator, exporter) | metrics such as total CEO comp | LLM unit-aware validation (self-reported) | ~ README unreachable on re-fetch |
| deedy/edgar | regex headings + OpenAI calls | exec info from comp sections | unknown | unknown; stale (last push 2025-01) |

Sources: C3, C4, C6, C7, SQ1-1–20, SQ2-18–19.

### D. Datasets and models outside GitHub
- pierjoe/SEC-DEF14A-2005-2022: raw text, 109,087 filings, 7.78 GB of parquet (~18.7 GB in memory), MIT, no labels (C9). Useful as a
  retrieval corpus or sampling frame for pre-2023 years.
- pierjoe/execcomp-ai: SCT images, HTML and VLM-extracted rows, MIT, work in progress (C8).
  Card says ~12,000 records; viewer showed ~111k rows (SQ3-1). Silver data at best.
- pierjoe/Qwen3-VL-4B-SCT-Classifier: SCT vs non-SCT table-image classifier, self-reported ~99%
  test accuracy; card text and tag name different base models (SQ3-6). [O, grade B]
- EDGAR-CORPUS: 10-K only, no DEF 14A (SQ3-8).

## What this means for building our own Claude Code solution
These are recommendations [O], derived from the findings above.

| Module | Best available approach found | Reuse |
|---|---|---|
| 7 PvP | XBRL ECD via edgartools | **reuse** edgartools (MIT) |
| 7 pay ratio | edgartools `extract_ceo_pay_ratio` (regex); LLM with quote check as fallback (Wang & Wang) | **reuse** + fallback |
| 1 SCT | edgartools `summary_compensation_table` first; schema-constrained Claude extraction when it returns nothing or fails the sum check; verbatim-quote check either way | **reuse** edgartools; copy ideas from Execcomp-AI, pennant |
| 9 director comp table | edgartools `director_compensation_table`; retainer/fee policy text needs an LLM | **reuse** + build |
| 4, 5, 6 other tables | nothing found; Execcomp-AI's 10-type table classifier is the closest | build; copy the classifier idea |
| 2, 3, 8 CD&A narrative | nothing found | build |
| 10 8-K 5.02 | edgartools typed 8-K items; sec-edgar-mcp `analyze_8k` gives item codes | reuse for retrieval; build extraction |

Design points the evidence supports:
1. **Citation by verbatim quote, checked in code** (pennant). This matches this repo's
   `check_quotes.py` pattern and the spec's "every value carries a citation".
2. **Deterministic numbers where a table or tag exists** (edgartools, FinRobot); LLM for
   odd tables, failed parses and narrative. edgartools has no test-set accuracy for its SCT
   extractor, so our golden set has to measure it before we rely on it.
3. **Row-sum reconciliation is a check, not an approval** (DEF-14A-Extraction vs ziqixu22:
   see disagreements).
4. **Build page numbers ourselves.** No tool returns them; proxy HTML page breaks and TOC page
   numbers are the available signals (SQ2-16).
5. **A Claude skill with parallel workers already exists as a pattern** (DEF-14A-Extraction),
   which fits this repo's `/research` and `/delegate` structure.
6. **Golden set must be hand-built.** No labelled data exists for Modules 2–6, 8–10.

## Where sources disagree
| Question | Position A | Position B | When each holds |
|---|---|---|---|
| Output format for LLM extraction | Constrained JSON via guided decoding (Execcomp-AI, SQ1-6) | Pipe-delimited rows, because small local models resist JSON (def14a-parser, SQ1-11) | A when the serving stack supports constrained decoding or tool schemas (Claude tool use does); B for small local models without it |
| Does a reconciling SCT total approve a row? | Yes, as the approval gate plus human review (ziqixu22, SQ1-12) | No: a reconciling total is not proof; read footnotes (DEF-14A-Extraction, SQ1-17) | Use reconciliation as a necessary check; it can pass with wrong column mapping |
| Pick the first matching table vs return less when ambiguous | First predicate match (OpenBB, SQ2-15) | Return fewer rows when ambiguous (eBull, SQ2-20) | First match is fine for well-formed proxies; for a citation-first tool, ambiguity should become a flag |
| What edgartools extracts from proxies | XBRL PvP; HTML only when a filing has no XBRL (`ProxyStatement.md`, SQ2-1–3) | Also per-NEO SCT, director comp, pay ratio, ownership from HTML (`core.py`, `html_extractor.py`, LEAD-5–7) | The code is current; the doc predates the HTML extractors (verifier C1) |
| execcomp-ai size | ~12,000 records (card) | ~111k rows (viewer) | Unresolved; the viewer may count rows, not filings (SQ3-1) |

## Outdated or superseded material
- deedy/edgar last pushed 2025-01-01; stale repos found but not used: RayHulala/DEF14A-Filling
  (2016), shrutisk91/textmining_DEF14A (2017), andrewtplatt/SNP500_DEF14A_Tracker (2022)
  (`notes/SQ2.md`).
- EDGAR-CORPUS last updated 2023-07-14 and covers 1993–2020.
- Wang & Wang use GPT-4o-mini (2024); accuracy on current models is untested.
- pierjoe/SEC-DEF14A-2005-2022 and Execcomp-AI stop at 2022, before PvP disclosures.
- edgartools' `ProxyStatement.md` predates its HTML extractors and understates what the library
  extracts (C1).
- dayu-agent's comment that "DEF 14A contains no XBRL" refers to financial statements; PvP has
  been XBRL-tagged since FY2022 proxies (C1).

## Method and limitations
- 3 researcher agents (≈43 tool calls) + ~15 lead calls for gaps (FinRobot, dayu-agent, arXiv
  abstract, edgartools code, repo metadata) + 2 claim-verifier agents (≈46 calls) for 10 claims:
  6 supported, 3 partial (fixed), 1 contradicted (C1, rewritten from the code). 58 evidence
  quotes checked against cached pages.
- **Blocked:** `gh api repos/...` per-repo endpoints returned HTTP 403 ("access not enabled") for
  repos outside this session's scope. Search endpoints and raw.githubusercontent.com worked, so
  file trees weren't browsable and some guessed paths 404'd (def14a-parser `extract.py`/`llm.py`/
  `core.py`, RA-Crew README on re-fetch). Tests were not confirmed for most repos.
- The arXiv PDF could not be cached, so the paper's per-field accuracy figures (seen only in a
  search snippet) are not reported here.
- Kaggle was not fetched directly; "nothing on Kaggle" rests on two web searches.
- Star counts and README claims are self-reports. Accuracy numbers (def14a-parser 89.5%,
  classifier ~99%) are the authors' own, not independently measured.
- Code-search hits not followed: assem1390/PDF_extraction, tianrking/sec-cli, workglow-dev/sec,
  KrishBakshi/sec-filings-qa-agent, martinkitukov/ai-sec-filing-analyzer,
  Mosaic-agent/Mosaic-fund-agent.

## Open questions
- Does the Wang & Wang dataset download exist and include the retrieval prompts?
- How accurate is edgartools' HTML SCT extractor across filers (layout variety, smaller
  reporting companies, multi-page tables)? No figures found; our golden set should measure it.
- Does edgartools' MCP server/skill expose `summary_compensation_table` to an agent directly?
- Would Execcomp-AI's 10-type table classifier prompt work with Claude on HTML tables (it was
  built for page images)?

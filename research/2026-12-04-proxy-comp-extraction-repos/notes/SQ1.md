# SQ1 notes (as of 2026-12-04)

## Answer
The field is thin: GitHub repo search for LLM + DEF 14A / SCT returns about 10 repos, nearly all under 15 stars and none with a full-scope comp agent. Only Execcomp-AI (VLM, SCT only) and def14a-parser (local LLM, CEO salary/total only) are real LLM comp extractors with code; pennant-proxy-harness has the best citation-checking design. Nothing found covers CD&A design, pay ratio, PvP, 8-K 5.02, termination/CIC or director comp as LLM extraction (Execcomp-AI only classifies those table types).

## Repo table
| Repo | Stars / pushed / license / lang | Extracts | Method | Validation / citations | Tests | Verdict |
|---|---|---|---|---|---|---|
| pierpierpy/Execcomp-AI https://github.com/pierpierpy/Execcomp-AI | 11 / 2026-02-04 / Apache-2.0 / Jupyter+Py | SCT 2005-2022; classifies 10 table types (director, grants, outstanding equity, termination, pension...) but extracts SCT only | MinerU PDF parse -> Qwen3-VL-32B classify (image+HTML) -> Qwen3-VL-32B extract with vLLM guided_json Pydantic; fine-tuned Qwen3-VL-4B false-positive filter; merge split tables via is_header_only+bbox | Year-as-row rule; total nullable. No row-sum check seen. Tracks page_idx+bbox per table, metadata with filing link. Dataset on HF (SQ3) | not seen | COPY IDEA (classify-then-extract, prompt, schema) |
| ajwalsh08/def14a-parser https://github.com/ajwalsh08/def14a-parser | 2 / 2026-05-22 / MIT / Py | CEO+NEO name,title,year,salary,total; board size, % independent, say-on-pay %, auditor, CEO bio | bs4 to lines; regex start/end find SCT (cap 8,000 chars); Ollama llama3.2/qwen2.5/gemma3; pipe-delimited rows + Q&A, not JSON | drops total if salary>total; fiscal year from table; self-reported 89.5% extracted on 1,347 bank proxies; no citations; only salary+total | not seen | COPY IDEA (cross-reference filter, Q&A governance) |
| dchen024/pennant-proxy-harness https://github.com/dchen024/pennant-proxy-harness | 1 / 2026-09-26 / none shown / TS | proxy-voting facts (governance, comp-related) per policy, not full comp | PDF page-anchored chunks w/ bbox, Voyage embeddings, Atlas vector search top-k, OpenRouter models; model returns {value, chunk_id, quote, fiscal_year} | code checks quote in chunk and value in quote (thousands/millions aware); error attribution parse/retrieval/extraction/citation; vitest | yes (vitest per README) | COPY IDEA (best citation design) |
| sepehrbeygi/DEF-14A-Extraction https://github.com/sepehrbeygi/DEF-14A-Extraction | 1 / 2026-06-21 / none shown / Py+sh | SCT, Outstanding Equity Awards, beneficial ownership | Codex/Claude skill; 10 filings per chunk, 20 parallel workers, gpt-5.4 medium; agent reads filing from URL, merge script validates schema | per-row source_filing_url, llm_confidence; plan says do not trust a row because total reconciles; footnotes read | not seen | COPY IDEA (skill + chunk-wave + merge prompts) |
| ziqixu22/sec-def14a-compensation-intelligence | 0 / 2026-11-15 / none shown / Py | CEO pay 5 insurers 2023-25, incentive weights (review queue) | NO LLM (rules) | component-total reconciliation, filing URL+accession+raw row, human review | yes (unittest) | skip for LLM; copy provenance/reconcile idea (belongs to SQ2) |
| jfimbett/RA-Crew https://github.com/jfimbett/RA-Crew | not checked | DEF 14A/10-K metrics e.g. Total CEO compensation | CrewAI+LangChain agents, RAG chunking, LLM validator | README only; code not read | unknown | skip/low confidence |
| bobmatnyc/edgar https://github.com/bobmatnyc/edgar | 0 / 2025-12-31 / none shown / Py | claims Fortune 100 exec comp via LLM | README now about generic extract-transform platform, Sonnet 4.5 codegen via OpenRouter | not read | claims tests | skip |
| deedy/edgar parse_exec_compensation.py | not checked | exec bios/education from DEF 14A with OpenAI | file head only (OpenAI client, sqlite) | not read | - | skip, unverified |
| AI4Finance-Foundation/FinRobot | 8,515 / 2026-12-02 / Apache-2.0 / Py | finrobot_desktop has ProxyCompensation model: CEO name, total comp, YoY %, pay ratio, provenance | parse lives in compute/proxy.py (404 at guessed path, unread); LLM use unverified | tests/audit/test_proxy_compensation_sanity.py exists (search hit) | yes | VERIFY LATER |
Not LLM-comp: talsan/ceopay (2020, rules), Joris-Ekpangbo (R 2016), elainecrutchley/EDGARnlp (2019), MaxwellDeLorenzo/def14a-ownership (ownership), FrankChen-CLC/SEC_ticker_crawler (rules, SQ2), RealSerendipity/FinRAG (generic filings RAG).

## Findings
- Execcomp-AI classification+extraction design, schema, column synonym mapping [E] SQ1-1..7
- def14a-parser regex locate + pipe Q&A prompts [E] SQ1-8..11
- Pennant per-fact citation (chunk_id, quote, value check) [E] SQ1-17,18
- DEF-14A-Extraction agent-plan workflow [E/O] SQ1-14..16
- Rule-based reconcile+provenance (no LLM) SQ1-12,13
- FinRobot ProxyCompensation model exists; method unverified SQ1-20

## Conflicts
- Prompt style: Execcomp-AI forces JSON via guided decoding; def14a-parser argues small instruction models resist JSON and uses Q&A/pipes. Holds for local small models vs vLLM guided_json.
- SCT plan says total-reconcile is not proof; ziqixu22 uses total reconcile as an approval gate plus review.
- bobmatnyc description says "LLM-powered extraction" but README is a generic platform.

## Not found
Nothing for: pay ratio, PvP, CD&A incentive design, termination/CIC, director comp, say-on-pay vote text, 8-K Item 5.02 as LLM extraction. Repo searches for "DEF 14A langchain/claude/openai", "director compensation SEC filings llm", "pay versus performance proxy llm", "pay ratio proxy statement extraction", "8-K item 5.02 llm executive departures", "proxy statement compensation openai pydantic", "CD&A compensation discussion llm" returned zero repos (repo-search AND semantics, so this proves thinness only for repo metadata, not code). Code search hits not followed: deedy/edgar, assem1390/PDF_extraction, tianrking/sec-cli, workglow-dev/sec, KrishBakshi/sec-filings-qa-agent, martinkitukov/ai-sec-filing-analyzer, Mosaic-agent/Mosaic-fund-agent. No notebooks beyond Execcomp-AI/pipeline.ipynb examined. Tests not confirmed for most repos. Prompts for DEF-14A-Extraction sample chunk prompt not read. def14a-parser file layout guessed (parser.py, extractor.py found).

## Blocked
gh per-repo endpoints (repos/OWNER/REPO, readme, contents) returned HTTP 403 "GitHub access not enabled for this session"; I did not request access. Used repo/code search (worked) and raw.githubusercontent.com via fetch_page (worked). So stars/push dates come from search results; file trees unseen, file paths guessed. Several paths 404 (FinRobot compute/proxy.py, def14a-parser llm.py/core.py/extract.py).

## Search log (approx 15 calls)
- 7 repo searches batch (search/disconfirm): 1 new repo from first, later broad ones gave ~12.
- code search 3 terms: ~10 new repos.
- README fetch batch: 5 ok. Source fetch batches: prompts/schemas/parser/extractor/plan.
- Broad repo searches (pay ratio, 8-K 5.02, CD&A, pydantic): 0 new except bobmatnyc.
- FinRobot code search: found ProxyCompensation.

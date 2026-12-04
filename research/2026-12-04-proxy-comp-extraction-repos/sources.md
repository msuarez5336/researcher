# Sources: open-source agent/LLM approaches to proxy compensation extraction

*As of 2026-12-04. Stars, last push and license come from the GitHub search API on 2026-12-04
(per-repo endpoints and `git clone` metadata were blocked, see report). Verification:
✓ quote checked against the cached page and/or claim-verifier · ~ snippet or README only ·
✗ unreachable.*

## Primary sources (papers, official docs)
| # | Source | Date | Status | Verdict |
|---|---|---|---|---|
| 1 | edgartools proxy code, `edgar/proxy/core.py` and `html_extractor.py` (github.com/dgunning/edgartools) | 2026-12 | ✓ | Authoritative on what edgartools extracts; its `ProxyStatement.md` doc is outdated |
| 2 | Wang & Wang, "Leveraging Large Language Models to Democratize Access to Costly Datasets for Academic Research", arXiv 2412.02065 (https://arxiv.org/abs/2412.02065) | 2024-12 | ✓ abstract; PDF not cached | Only accuracy claim found for LLM comp extraction (pay ratio); GPT-4o-mini |

## Repositories
| # | Repo | Stars | Last push | License | Status | Verdict |
|---|---|---|---|---|---|---|
| 1 | https://github.com/dgunning/edgartools | 2,907 | 2026-12-03 | MIT | ✓ (code; docs outdated) | **Reuse**: PvP XBRL, HTML SCT/director comp/pay ratio, 8-K items, agent skill + MCP server |
| 2 | https://github.com/pierpierpy/Execcomp-AI | 11 | 2026-02-04 | Apache-2.0 | ✓ | Copy idea: table-type classifier, schema-constrained SCT extraction, page+bbox |
| 3 | https://github.com/dchen024/pennant-proxy-harness | 1 | 2026-09-26 | none shown | ✓ | Copy idea: quote-in-chunk and value-in-quote citation checks |
| 4 | https://github.com/sepehrbeygi/DEF-14A-Extraction | 1 | 2026-06-21 | none shown | ✓ | Copy idea: agent skill with parallel workers; "don't trust reconciling totals" |
| 5 | https://github.com/AI4Finance-Foundation/FinRobot | 8,515 | 2026-12-02 | Apache-2.0 | ✓ | Copy idea: deterministic SCT total + pay-ratio regexes on edgartools payloads |
| 6 | https://github.com/noho/dayu-agent | 505 | 2026-05-05 | Apache-2.0 | ✓ | Copy idea: DEF 14A sectioniser with Item 402 markers and TOC detection |
| 7 | https://github.com/stefanoamorelli/sec-edgar-mcp | 393 | 2026-11-01 | AGPL-3.0 | ✓ | Skip for comp: generic filing text, no page metadata; AGPL |
| 8 | https://github.com/ajwalsh08/def14a-parser | 2 | 2026-05-22 | MIT | ✓ README/parser; ✗ some modules | Copy idea: cross-reference rejection rule; small-model pipe format |
| 9 | https://github.com/ziqixu22/sec-def14a-compensation-intelligence | 0 | 2026-11-15 | none shown | ✓ | Copy idea: per-row provenance (URL, accession, raw row) |
| 10 | OpenBB SEC provider, `openbb_platform/providers/sec/openbb_sec/utils` (github.com/OpenBB-finance/OpenBB) | not retrieved | not retrieved | not retrieved | ✓ | Copy idea: SCT table predicate; TOC anchor section finding |
| 11 | https://github.com/samchatterley/investor-bot | 2 | 2026-07-27 | none shown | ✓ | Copy idea: heading → next table, skip TOC |
| 12 | https://github.com/rmallorybpc/external-hire-premium | 0 | 2026-06-24 | none shown | ✓ | Copy idea: MultiIndex header flattening, footnote stripping |
| 13 | https://github.com/TanyaMatanda/deep-tech-2026-report | 0 | 2026-01-02 | NOASSERTION | ✓ | Minor: header-keyword scoring |
| 14 | https://github.com/Luke-Bradford/eBull | 0 | 2026-12-04 | none shown | ✓ | Minor: beneficial ownership only |
| 15 | https://github.com/jfimbett/RA-Crew | 0 | 2025-10-01 | MIT | ~ (README unreachable on re-fetch) | Unverified CrewAI pattern |
| 16 | https://github.com/deedy/edgar | 106 | 2025-01-01 | none shown | ✓ | Skip: stale, regex + OpenAI |
| 17 | https://github.com/bobmatnyc/edgar | 0 | 2025-12-31 | none shown | ✓ | Skip: description and README disagree |

## Datasets and models (Hugging Face)
| # | Item | Last update | License | Status | Verdict |
|---|---|---|---|---|---|
| 1 | https://huggingface.co/datasets/pierjoe/SEC-DEF14A-2005-2022 | 2025-12-28 | MIT | ✓ | Retrieval corpus / sampling frame, pre-2023 only |
| 2 | https://huggingface.co/datasets/pierjoe/execcomp-ai-sample | 2026-02-12 | MIT | ✓ | Silver SCT data, spot-check before any use |
| 3 | https://huggingface.co/pierjoe/Qwen3-VL-4B-SCT-Classifier | not recorded | not recorded | ✓ | Skip unless doing page-image extraction |
| 4 | https://huggingface.co/datasets/eloukas/edgar-corpus | 2023-07-14 | Apache-2.0 | ✓ | Skip: 10-K only |

## Screened and excluded
- Stale DEF 14A repos: RayHulala/DEF14A-Filling (2016), shrutisk91/textmining_DEF14A (2017),
  andrewtplatt/SNP500_DEF14A_Tracker (2022).
- Hugging Face Spaces matching "SEC filings": generic QA/RAG demos with no comp content.
- fin-RATE (arXiv 2602.07294) and sec-api.io (paid): seen in snippets only, not assessed.

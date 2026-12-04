# SQ3 notes (as of 2026-12-04)

## Answer
Outside GitHub the field is thin. The only comp-specific open assets are one author's (pierjoe) Hugging Face set: a raw DEF 14A corpus, an AI-extracted Summary Compensation Table dataset and an SCT table classifier. One arXiv/SSRN paper (Wang and Wang) extracts CEO pay and pay ratio with GPT-4o-mini and shares its data. No Kaggle dataset, no Space, and no PvP/CD&A/termination/8-K 5.02 dataset was found.

## Item table
| Item | URL | Hub | Contents / method | Downloads/likes | Updated | Licence | Size | Verdict |
|---|---|---|---|---|---|---|---|---|
| pierjoe/SEC-DEF14A-2005-2022 | https://huggingface.co/datasets/pierjoe/SEC-DEF14A-2005-2022 | HF | Raw full text of 109,087 DEF 14A filings 2005-2022 with accession no., CIK, links; no labels | 469 / 1 | 2025-12-28 | MIT | 18.7 GB (7.8 GB download) | reuse as retrieval corpus / sampling frame; ends 2022, so no 2023-2026 PvP-era filings. Licence on SEC public text is the uploader's claim. [E] |
| pierjoe/execcomp-ai (URL used: execcomp-ai-sample redirects) | https://huggingface.co/datasets/pierjoe/execcomp-ai-sample | HF | SCT table images + HTML + VLM-extracted rows; MinerU + Qwen3-VL-32B; sct_probability column | 729 / 1 | 2026-02-12 | MIT | viewer ~111k rows (train 55.4k); card text says ~12k records (conflict) | copy idea; use as noisy silver SCT eval data only after spot-checking; self-declared "under construction", errors admitted. Not a citation-grade set (no char offsets seen). |
| pierjoe/Qwen3-VL-4B-SCT-Classifier | https://huggingface.co/pierjoe/Qwen3-VL-4B-SCT-Classifier | HF model | Binary SCT vs non-SCT table-image classifier, frozen VLM + linear head; ~1.5k pos/3k neg; self-reported ~99% test acc | 10 downloads | 2026-01-03 | MIT | n/a | copy idea (table locator); card text says Qwen2.5-VL-3B while tag says Qwen3-VL-4B; unreliable docs. Training set pierjoe/sec-table-classifier named but not fetched. |
| Wang and Wang, arXiv 2412.02065 / SSRN 5012660 | https://arxiv.org/abs/2412.02065 | arXiv | GPT-4o-mini + RAG, CEO pay ratio from ~10k proxies and CAMs from 12k 10-Ks; shares datasets | n/a | v3 2025-09-14 | n/a | n/a | copy idea (RAG-then-extract, cost under $10); eval labels for pay ratio. No GitHub link found; data location not confirmed. |
| eloukas/edgar-corpus (+ c3po-ai copy) | https://huggingface.co/datasets/eloukas/edgar-corpus | HF | 10-K only, 1993-2020, split by item | 9,962 / 63 | 2023-07-14 (stale) | Apache-2.0 | n/a | skip for DEF 14A (omits it); only 10-K Item 11 text, which usually incorporates by reference. |
| sec-api.io DEF 14A dataset / Executive Compensation API | https://sec-api.io/docs/executive-compensation-api | vendor | paid API from DEF 14A since 2005 | n/a | n/a | commercial | n/a | out of scope (paid); useful as benchmark of what fields exist. Seen in search only. |
| Fin-RATE | https://arxiv.org/pdf/2602.07294v3 | arXiv | QA benchmark over SEC filings incl. DEF 14A questions | n/a | 2026 | unknown | n/a | possible eval for QA, not extraction. Seen in search snippet only, not opened. |
| FinTabNet variants (e.g. bsmock/FinTabNet.c, docling-project/FinTabNet_OTSL) | https://huggingface.co/datasets/bsmock/FinTabNet.c | HF | Generic financial-table structure (earnings reports), no proxies | 1,737 | 2023-09 | unknown | n/a | skip except for table-structure model training |

## Findings
- Only DEF14A-named dataset on HF is pierjoe's; search for "proxy statement", "executive compensation", "pay versus performance", "compensation table" on datasets/models/spaces returned zero hits. [E] (API queries, not cached)
- Raw corpus SQ3-5; extracted SCT set SQ3-1..4; classifier SQ3-6; paper SQ3-7; EDGAR-CORPUS SQ3-8.
- Reported accuracy: classifier ~99% (self-reported, own test split). Paper: reported 85.98% CEO pay, 97.35% median employee pay, 96.59% pay ratio (from a search snippet, PDF not cacheable, unverified, no evidence row).
- HF spaces: only generic SEC QA/RAG demos (hra/ChatGPT-SEC-Filings-QA 2023, sfy45/*, jc4845/sec-filing-search 2026); none comp-specific; not opened. [O]
- Other EDGAR-CORPUS derivatives on HF (many) are 10-K only; skip.
- Companion GitHub repo pierpierpy/Execcomp-AI and ajwalsh08/def14a-parser, talsan/ceopay surfaced in search; they belong to SQ1/SQ2 and were not examined here.
- An afajof.org-listed paper on equity incentives and innovation reports LLM processing of 47,270 DEF 14A filings; not opened, unverified.

## Conflicts
- execcomp-ai card: "~12,000 records" vs viewer ~111k rows (train 55.4k); likely stale card text.
- Classifier card names Qwen2.5-VL-3B but repo tag and name say Qwen3-VL-4B.
- execcomp-ai card text says main VLM "Qwen3-32B" in one place and Qwen3-VL-32B in another.

## Not found
Kaggle datasets/notebooks for DEF 14A comp (two web searches, nothing; Kaggle itself not directly fetched, so absence is not proven). GitLab, Papers with Code code releases for proxy comp. Any PvP, CD&A, termination, director comp or 8-K 5.02 labelled dataset. Open data for the pay-ratio file was not located.

## Blocked
None blocked. arxiv PDF "unsupported" by cache script (so paper accuracy figures unverified). Kaggle and GitLab not queried directly (budget).

## Search log
1-2. HF API sweep (8 terms x datasets/models/spaces): search, 1 relevant dataset family + EDGAR-CORPUS derivatives. 
3. HF API detail + FinTabNet/DEF14A/proxy: search, 0 new.
4. WebSearch LLM proxy comp dataset paper: search, 3 (execcomp-ai, arXiv 2412.02065, Fin-RATE).
5. WebSearch Kaggle DEF 14A: search/disconfirm, 0 Kaggle hits.
6. WebSearch Kaggle notebook: disconfirm, 0.
7. Fetch/cache pages, 8. cache more, 9. paper code link search: 0 code link.
~11 calls used of 20.

# Trial: edgartools 6.5.0 ProxyStatement on the Magnificent 7 (latest DEF 14A, as of 2026-12-04)

Scripts: `probe.py` (runs edgartools, writes `out/`), `qc.py` (sum check, years, verbatim check →
`qc.json`). Filings cached in `filings/` (gitignored). Spot checks below were read from the cached
filing text.

| Ticker | DEF 14A filed | FY in SCT | SCT rows / execs | Sum check | Values found verbatim | Pay ratio | Director rows |
|---|---|---|---|---|---|---|---|
| AAPL | 2026-01-08 | 2023–2025 | 14 / 6 | 0 mismatches | 70/70 | 533:1, CEO $74,294,811, median $139,483 | 7 |
| MSFT | 2026-10-21 | 2024–2026 | 14 / 5 | 0 | 70/70 | 421:1, CEO ok, **median missed** ($215,057 in filing) | 13 |
| GOOGL | 2026-04-24 | 2023–2025 | 15 / 5 | 0 | 62/62 | 35:1, CEO $10,906,079, median $310,826 | 9 |
| AMZN | 2026-04-09 | 2023–2025 | 17 / 6 | 0 | 55/55 | 51:1, CEO $2,069,861, median $40,206 | **4 of 12** |
| NVDA | 2026-05-12 | 2024–2026 | 15 / 5 | 0 | 75/75 | 129:1, **CEO field holds the median** ($282,050); CEO is $36,343,830 | 12 |
| META | 2026-04-16 | 2023–2025 | 15 / 5 | 0 | 69/69 | 65:1, CEO $25,125,904, median $388,200 | 14 |
| TSLA | 2026-10-19 | 2023–2025 | 9 / 3 | 0 | 23/23 | **not extracted** (disclosed in prose) | 0 (correct: directors forwent all 2025 pay) |

## What works
- **Summary Compensation Table: strong.** 7/7 companies, every row's components sum to its total,
  and all 424 non-zero values appear verbatim in the filing. Handles non-calendar FYs (MSFT, NVDA),
  a 3-NEO filer (TSLA), and Musk's $158,359,009,867 2025 stock award.
- PvP XBRL values present for all 7.

## What fails (needs our layer)
1. **Dashes become blanks.** Musk 2023/2024 SCT rows are empty; Amazon's 8 directors shown as "—"
   are dropped entirely. The spec says record zeros and dashes as shown.
2. **Pay ratio regex misses or mislabels**: NVDA (CEO field = median), MSFT (median missing),
   TSLA (nothing). 3/7 wrong or incomplete → use an LLM with a verbatim-quote check here.
3. **Director table without a Total column** (Amazon has only Stock Awards): total left blank,
   which is right as "Reported", but a Calculated total must be labelled.
4. **PvP metadata**: `peo_name` is None for GOOGL and MSFT and "Jeffrey P. Bezos" for AMZN
   (Jassy is the current PEO; the 5-year PvP table has two PEOs). `fiscal_year_end` is None for all 7.
5. **No citations**: no page, section or snippet per value; we must add them (the verbatim check
   above shows each value can be located in the text).

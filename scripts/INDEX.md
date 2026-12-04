# Scripts index
Check here before doing mechanical or repeated work; run a listed script instead of redoing it.
Add a row whenever `/codify` (or you) adds a script.

| Script | What it does | Example | Skill |
|---|---|---|---|
| `scripts/run_status.py` | One-screen status of a research run: deliverables, evidence counts per sub-question, page cache, verdicts | `python3 scripts/run_status.py research/<run> --quotes` | — |
| `.claude/skills/research/scripts/fetch_page.py` | Cache page text for quoting | `python3 .claude/skills/research/scripts/fetch_page.py --run-dir RUN URL` | used by `/research` |
| `.claude/skills/research/scripts/check_quotes.py` | Check every evidence quote against the cached page | `python3 .claude/skills/research/scripts/check_quotes.py --run-dir RUN` | used by `/research` |
| `.claude/skills/codify/bin/claude-run` | Run a skill unattended on Haiku with limits; fail on errors or permission denials | `.claude/skills/codify/bin/claude-run <skill> [args]` | used by `/codify` |
| `.claude/skills/proxy-comp/scripts/proxy_comp.py` | Proxy comp: fetch DEF 14A, extract SCT + director table with page/snippet, screen supplements, pay-ratio passages, standard table (needs edgartools==6.5.0, EDGAR_IDENTITY) | `python3 .claude/skills/proxy-comp/scripts/proxy_comp.py extract proxy/<run>` | used by `/proxy-comp` |
| `.claude/skills/proxy-comp/scripts/check_values.py` | Check every proxy value: snippet on cited page, value in snippet, SCT sums, FY rows, pay-ratio cross-checks | `python3 .claude/skills/proxy-comp/scripts/check_values.py proxy/<run>` | used by `/proxy-comp` |

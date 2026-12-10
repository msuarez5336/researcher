# Scripts index
Check here before doing mechanical or repeated work; run a listed script instead of redoing it.
Add a row whenever `/codify` (or you) adds a script.

| Script | What it does | Example | Skill |
|---|---|---|---|
| `scripts/run_status.py` | One-screen status of a research run: deliverables, evidence counts per sub-question, page cache, verdicts | `python3 scripts/run_status.py research/<run> --quotes` | — |
| `.claude/skills/research/scripts/fetch_page.py` | Cache page text for quoting | `python3 .claude/skills/research/scripts/fetch_page.py --run-dir RUN URL` | used by `/research` |
| `.claude/skills/research/scripts/check_quotes.py` | Check every evidence quote against the cached page | `python3 .claude/skills/research/scripts/check_quotes.py --run-dir RUN` | used by `/research` |
| `.claude/skills/codify/bin/claude-run` | Run a skill unattended on Haiku with limits; fail on errors or permission denials | `.claude/skills/codify/bin/claude-run <skill> [args]` | used by `/codify` |
| `dentists/ingest_tsbde.py` | Download Texas dental board licensees; keep active DFW general dentists | `python3 dentists/ingest_tsbde.py` | — |
| `dentists/yelp.py` | Fetch Yelp rating and count for chosen dentists (24-hour cache) | `python3 dentists/yelp.py --zip 75206` | — |
| `dentists/score.py` | Score dentists and write `dentists/data/report.html` | `python3 dentists/score.py --zip 75206` | — |

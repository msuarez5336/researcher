# Scripts index
Check here before doing mechanical or repeated work; run a listed script instead of redoing it.
Add a row whenever `/codify` (or you) adds a script.

| Script | What it does | Example | Skill |
|---|---|---|---|
| `scripts/run_status.py` | One-screen status of a research run: deliverables, evidence counts per sub-question, page cache, verdicts | `python3 scripts/run_status.py research/<run> --quotes` | — |
| `.claude/skills/research/scripts/fetch_page.py` | Cache page text for quoting | `python3 .claude/skills/research/scripts/fetch_page.py --run-dir RUN URL` | used by `/research` |
| `.claude/skills/research/scripts/check_quotes.py` | Check every evidence quote against the cached page | `python3 .claude/skills/research/scripts/check_quotes.py --run-dir RUN` | used by `/research` |
| `.claude/skills/codify/bin/claude-run` | Run a skill unattended on Haiku with limits; fail on errors or permission denials | `.claude/skills/codify/bin/claude-run <skill> [args]` | used by `/codify` |
| `.claude/skills/brand-deck/scripts/extract_brand.py` | Read a company template (and decks its people made) into `brand.json` | `python3 .claude/skills/brand-deck/scripts/extract_brand.py T.potx --name "Acme" --out brands/acme/brand.json --examples A.pptx` | used by `/brand-deck` |
| `.claude/skills/brand-deck/scripts/deck_lint.py` | Check a .pptx for off-brand, unfinished and AI-looking habits; `--titles` prints the storyline | `python3 .claude/skills/brand-deck/scripts/deck_lint.py D.pptx --brand brands/acme/brand.json` | used by `/brand-deck` |

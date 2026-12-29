# Agent Reach: safety scan and fit for C02/C04

Checked 2026-12-29. Repo `Panniantong/Agent-Reach`, commit `6b0b283` (2026-12-28), v1.6.3, MIT.
Nothing was installed or run. The repo and its npm dependency OpenCLI 2.0.3 were downloaded and read.

## Method
- NVIDIA SkillSpector 2.14.0, static rules only (`--no-llm`): whole repo, its skill folder, and the
  four skills that ship inside OpenCLI.
- Own pass over every text file: hidden or bidirectional Unicode, override phrases in English and
  Chinese, encoded payloads, remote-shell lines.
- Read by hand: both SKILL files, references, install guide, llms.txt, the Reddit, X, web and
  session-copy code, and the tool installer.
- Not covered: the CloakBrowser binary, OpenCLI's site code beyond Reddit search, images, the hosted
  Cloud service, and any later release. Three files were only partly parsed by the scanner; of those,
  `backends/opencli.py` was read in full, `manage.py` and `docs/troubleshooting.md` were not.

## Prompt injection: none found
- Skill folder: 0 findings, "SAFE". No hidden characters in the repo or in OpenCLI.
- Whole repo: score 100, "DO_NOT_INSTALL", 123 findings. All CRITICAL and HIGH ones were reviewed. None
  shows malicious behaviour: many are test files, SSRF hits are blocklists, and the one CRITICAL is
  a request to the tool's own browser on 127.0.0.1.
- OpenCLI skills: three "SAFE", one "CAUTION" for telling the agent to read its own reference file.
- Mild steering, not injection: agents are told not to name the tools when a platform fails, to show the
  install report word for word, and may mention the paid Cloud once after a login or block error
  (`AGENT_REACH_NO_CLOUD_HINT=1` turns that off).
- No filter for injected text inside fetched posts was found, so posts must still be treated as data.

## Risks that matter
1. **Bot-detection evasion.** Its preferred browser is CloakBrowser, whose own description is "Stealth
   Chromium that passes every bot detection test". The binary has a separate, non-MIT licence.
2. **Login copying.** On first use of a site it copies that site's cookies from the user's Chrome, if the
   OpenCLI extension is connected. Its README advises a secondary account because platforms may
   restrict accounts used for automation.
3. **Install footprint.** `setup` links its skill into every AI tool found on the machine. The install guide
   pipes a remote script to a shell for `uv` and installs the latest release, not a pinned one.
   The PyPI package called `agent-reach` is a different project.

## Fit per platform
| Platform | How it reads | Fits the set's rules? |
|---|---|---|
| Reddit | Logged-in browser calling `/search.json`; needs login | No |
| X | Logged-in browser; needs login, "experimental" | No |
| Instagram | Logged-in browser; users and their posts only, no topic search | No |
| LinkedIn | Jobs only, no post search | Not useful |
| TikTok | Paid Cloud only | Unknown, see SQ6 |
| YouTube | yt-dlp, no login: search and subtitles | Unclear; YouTube's terms ban automated access (SQ4) |
| Hacker News | No channel | Use the official API |
| Web search | Exa's public endpoint, no key | Promising, see SQ7 |
| Page reading | Jina Reader, then Exa | Only for sites that allow it; not to get round a block |

The set's rules (`plans/2026-12-26-ai-commerce-research-set.md`) bar personal logins and bypassing blocks.

## Test of the useful part
One keyless call to `https://mcp.exa.ai/mcp` ("founder shares results of online store run by AI
agents", 10 results, no site filter) returned 10 results with 539 to 8,783 characters of text each; 8 had
a date. Three were LinkedIn posts. Agent Reach is not needed to call it. Not checked: Exa's limits and terms.

## Verdict
Don't install it for C04. Take the one useful idea, Exa search, and check its terms in SQ7.

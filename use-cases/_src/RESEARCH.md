# Use cases: research notes (2026-12-11)

## Sources
- Format reference: academy.claude.com/use-cases. A page has: 1) describe the task (a copyable prompt),
  2) give context (connectors, setup), 3) what Claude creates (a real example output), 4) follow-up prompts,
  5) tips and troubleshooting, 6) try it. Hub: category filters + cards with thumbnails and reading time.
- Earlier Heardly research: `LiveTranscriber/Plugin Codex/materials/2026-10-25-heardly-mcp-skills.md`
  (41 use cases with sources, competitor MCP tools, gaps, 26 proposed skills). The 20 topics here come from it.
- Competitor use-case pages checked on 2026-12-11: Superwhisper `/use-cases` (by profession: writers,
  accessibility, developers, enterprise; by workflow: meetings, offline, dictation), Wispr Flow `/use-cases`
  (per app: Cursor, Claude, ChatGPT, Slack, Gmail, Notion…). Granola and Otter have no public use-case hub
  (404 / sign-in wall).

## What the research says (short)
1. The use case users confirm most is memory across meetings ("what did we decide about X", with a quote).
   Heardly's relay keeps 3 calls, so long memory is the transcripts folder + an agent (meeting-memory).
2. Live help is wanted as "catch up / don't miss", not as coaching in the ear. Sales reps reject voice hints.
3. Dictation into coding agents is the best-confirmed dictation use case (4+ sources).
4. Local-only is no longer a differentiator alone; live inside Claude/ChatGPT without a bot, Russian, and
   ready assistants are.
5. Privacy blind spot: the LLM step goes to the cloud. Say plainly what goes online in every MCP article.
6. Avoid candidate-side interview hints (Cluely backlash).

## Facts found while preparing (for the owner)
- `AIFeatures.isEnabled = false` since 2026-10-18 (commit ea7f738): the local AI summary panel is hidden in the app,
  but `docs/pricing.html` and `PRODUCT.md` still list «ИИ-панель с саммари» under Pro. The use cases do not mention it.
- `docs/privacy.html` says the transcript text never goes online, which is no longer true with «Живой звонок в чатах» on.

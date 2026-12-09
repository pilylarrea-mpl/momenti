---
name: start
description: Set up the MOMENTI marketing agent. Use when the user says "start", "set up marketing", or when context/brand.md still has (?) marks. Reads the site and notes, drafts the brand context, asks only what it cannot find.
---

# Start

1. Read `context/brand.md`. List every line marked (?).
2. Read what exists before asking: the site pages in the repo root (`index.html`, `collections.html`, `the-house.html`, `join.html`, `legal.html`), `CONVERSIONS.md`, and the Notion pages "Momenti" and "Momenti Inbox" if Notion is connected.
3. Fill every (?) you can prove from those sources. Cite where each came from in a short note beside the line.
4. Ask the user at most five questions, only for things that cannot be found: price and lead time, ad budget, the reservation target, who the buyer is, what is off limits.
5. Check which tools are connected (Metricool, Windsor.ai, Notion, Canva, Gmail, Calendar). Write a "Connected" list in `context/brand.md`. For each missing tool, say what skill is limited.
6. Save. Then offer to run `site-audit-plan`. Do not run it without a yes if it will take long.

Rules: never invent a fact about the brand. If it is not in a source and the user did not say it, it stays (?). Follow the approval rule in README.md.

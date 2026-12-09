---
name: site-audit-plan
description: Audit the MOMENTI site and build the prioritised marketing plan in context/plan.md. Use for "what should we do", "make a plan", "audit the site", or at the start of a month.
---

# Site audit and plan

Magister's core loop: audit first, then a ranked task list built on the audit.

## Steps
1. Read `context/brand.md`. If it is mostly (?), run `start` first.
2. Audit the live pages (fetch houseofmomenti.com if reachable, else the repo HTML). For each page note: the one promise, the one action, what is missing (reason for the price, proof, story, shipping or returns), speed problems, broken links, missing titles or descriptions, schema, share images.
3. Pull numbers if Windsor.ai has them: Google Analytics sessions, sources and conversions, Search Console queries, Meta and TikTok results, Instagram followers and reach. State the date range. If a source is not connected, say "no data" and do not estimate.
4. Write `context/plan.md`: a table of tasks, each with: id, funnel stage (Acquisition, Activation, Retention, Revenue, Referral), what, why (point to the audit finding or number), effort (S/M/L), expected effect (low/med/high, and why), which skill does it, and whether it needs approval to publish or spend.
5. Rank by effect over effort. Mark the top three "next".
6. Show the user the top three and ask which to start. Do not begin any task before that.

Rules: every task must trace to a finding or a number. No generic "post more". A task the user rejects is logged in `log/approvals.md` and not re-proposed.

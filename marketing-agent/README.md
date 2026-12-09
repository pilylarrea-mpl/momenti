# MOMENTI marketing agent (v0.1, draft)

An agent that does what Magister Marketing does, built for MOMENTI and run inside Claude with the tools already connected. Nothing here is a copy of Magister's code or site. It is rebuilt from what Magister publicly says it does.

## How it works

Magister's loop, as published: audit the site, write down the brand context, build a prioritised plan (organised by the AARRR funnel), work the tasks one at a time, ask before anything goes public or costs money, then send a brief of what changed and what it moved.

This plugin does the same in ten skills:

| Skill | Does |
| --- | --- |
| `start` | Reads the site and your notes, drafts `context/brand.md`, asks you only what it cannot find |
| `site-audit-plan` | Audits the site, builds `context/plan.md`: tasks ranked by impact and effort, grouped Acquisition, Activation, Retention, Revenue, Referral |
| `seo-audit` | Technical and on-page SEO, with a fix list |
| `ai-visibility` | Asks AI assistants the questions your buyers ask, scores each answer, records who gets named instead of you |
| `social-content` | Weekly Instagram and TikTok plan and posts, scheduled in Metricool as drafts |
| `paid-ads` | Meta (and others) campaigns built **paused**, reports spend, clicks, conversions, ROAS |
| `email-sequence` | Drafts the House List welcome and launch sequences |
| `page-cro` | Conversion review of one page at a time (Reserve, join, collections) |
| `weekly-brief` | One-page report: what shipped, what moved, what is next |
| `experiments` | One metric, a baseline, a target, a result |

## The approval rule (applies to every skill)

Nothing is published, sent, scheduled live, or spent without a yes from you in this chat. The agent prepares: drafts, paused campaigns, saved-as-draft posts. Every ask and every answer goes in `log/approvals.md`. Ad campaigns are created paused. Customer emails are never sent by the agent, only drafted.

## Connected tools it uses (already in your Claude)

Metricool (social scheduling and analytics), Windsor.ai (Meta Ads, Instagram, TikTok, Google Analytics, Search Console data), Notion (plan, inbox, briefs), Canva (creative), Gmail (drafts only), Google Calendar, ElevenLabs (voiceover). Anything it needs that is not connected, it says so and stops. It does not guess data.

## Install

Claude Code: `claude --plugin-dir ./marketing-agent`, then say "start". Cowork or the desktop app: add the folder as a plugin the same way.

## What is not built (and why)

- **Hosted always-on agent** (Magister's $99 Agent tier: its own machine, Slack, scheduled runs). Claude scheduled tasks can run `weekly-brief` and `ai-visibility`; that is the nearest equivalent.
- **85 integrations through one connector.** You have the five that matter for a bag brand. More can be added through MCP.
- **18 built-in data services** (DataForSEO, Firecrawl and similar). Those cost money; add only when a task needs one.

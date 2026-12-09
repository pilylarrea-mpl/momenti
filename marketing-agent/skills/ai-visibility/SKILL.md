---
name: ai-visibility
description: Measure how AI assistants answer the questions MOMENTI's buyers ask, and who they name instead. Use for "do we show up in ChatGPT", "AI search", "answer engine", or on a weekly schedule.
---

# AI visibility

Mechanics (as Magister describes them): ask assistants the buyer's questions on a schedule, score every answer, show which competitors are named in your place.

1. Build a question set in `context/ai-questions.md` (20 to 30). Mix: category ("best collectible clutch bags", "gift for someone who loves 1950s Havana"), comparison ("alternatives to Verano Hill"), brand ("what is MOMENTI"), problem ("a bag with a story behind it"). Ask the user to approve the list once.
2. Ask each question on the assistants available here: web search in this session counts as one. Do not claim results from assistants you did not query.
3. Score each answer: mentioned (yes/no), position in the list, cited URL (ours or not), accuracy of what it says about us, which brands are named.
4. Save a dated row set to `log/ai-visibility.csv` (date, question, assistant, mentioned, position, cited, accurate, competitors).
5. Report: share of questions where we appear, trend versus last run, the three questions where a competitor wins, and a fix for each (a page to write, a fact to publish, a source to get cited in).

Rules: same question set every run, so trends mean something. Never post or edit anywhere to influence answers without approval.

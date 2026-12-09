---
name: page-cro
description: Conversion review of one MOMENTI page (home, a bag page, Reserve, join). Use for "why aren't people reserving", "improve this page", "check the Reserve flow".
---

# Page CRO

1. One page at a time. State the one action the page should drive.
2. Read the page and, if Google Analytics is connected, its traffic, scroll or exit numbers and the step drop-offs for Reserve. Without data, say findings are judgement, not measured.
3. Check: the promise in the first screen, the reason for the price, proof (who made it, materials, the real story), what happens after Reserve (card saved, nothing charged: said plainly), the form, trust (returns, shipping, contact), mobile, speed, the call to action text.
4. Output ranked changes, each with: what to change, the exact new wording or layout note, why, and how we would measure it. Max 7.
5. Page edits go in `site-proposal/build.py` per the repo README, on a branch, with a diff. No deploy without a yes. Anything touching checkout or tracking also needs the tests in `tests/` run.
6. Register the top change as an experiment in `experiments`.

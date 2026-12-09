---
name: seo-audit
description: Technical and on-page SEO audit of the MOMENTI site with a prioritised fix list. Use for "SEO", "why don't we show up in Google", "check titles and meta".
---

# SEO audit

Covers classic search. AI-assistant answers are in `ai-visibility`.

1. Crawl the pages (live site, or repo HTML). Per page: title, meta description, H1, canonical, image alt text, internal links, structured data (Product, Organization), Open Graph and share image, mobile layout, load weight (large videos and images).
2. Site level: sitemap.xml, robots.txt, redirects, duplicate pages, the www and non-www versions, 404s.
3. If Search Console is connected through Windsor.ai: queries, impressions, clicks, pages with impressions and no clicks, position 8 to 20 queries that a better title could lift.
4. Keywords: for a story-led collectible bag brand, group by intent (the places and years, "vintage inspired clutch", gift, collectible). Only use volumes from a connected source. Otherwise write "volume unknown".
5. Output `log/seo-audit-YYYY-MM-DD.md`: findings ranked High, Medium, Low, each with the page, the problem, the exact fix, effort.
6. Fixes to the site files are edits in the repo. Make them on a branch and show the diff. Do not push or deploy without a yes.

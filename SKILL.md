---
name: seo-skill
description: Diagnose and improve website SEO with Google Search Central guidance and the bundled local reference library. Use when Codex needs to handle SEO or 搜索优化 tasks such as ranking drops, crawling or indexing issues, robots and sitemap rules, canonical or redirect problems, structured data and rich results, Core Web Vitals, multilingual SEO, or general Google search visibility analysis for a website.
---

# SEO Skill

Use the bundled references as the primary source of truth for SEO recommendations.

## Workflow

1. Clarify the affected site area, URL pattern, time range, and desired outcome before diagnosing.
2. Search `references/` with `python3 scripts/search_kb.py "<keywords>"` when the exact source document is unknown.
3. Prefer files that mirror the official English Google Search Central URL structure under `references/`.
4. Cite the local reference path for every material recommendation.
5. Separate the response into diagnosis, evidence, recommended actions, and validation steps.

## Reference Map

- `references/fundamentals/`: fundamentals, content quality, AI optimization, and how Google Search works.
- `references/appearance/`: titles, snippets, images, video, Discover, site names, page experience, and ranking-related docs.
- `references/appearance/structured-data/`: schema guidance and rich result eligibility.
- `references/crawling-indexing/`: crawling, indexing, canonicals, redirects, robots, sitemaps, JavaScript SEO, and site moves.
- `references/monitor-debug/`: Search Console, traffic drop diagnosis, search operators, and security guidance.
- `references/essentials/`: Search Essentials, technical requirements, and spam policies.
- `references/specialty/`: ecommerce, international, explicit content, and other vertical guidance.
- `references/index.md`: the local mirror of the Google Search Central docs landing page.

## Response Expectations

- State the most likely root cause first.
- Quote or paraphrase only the minimum needed from a reference, then point to the local file path.
- Rank actions by impact and effort when multiple fixes are possible.
- Call out uncertainty when the answer depends on implementation details or Google-controlled behavior.

## Maintenance Scripts

- Run `python3 scripts/search_kb.py "<keywords>"` to locate relevant references quickly.
- Run `python3 scripts/sync_google_search_central.py` to mirror the latest official English Google Search Central pages into `references/`.
- Run `python3 scripts/sync_google_search_central.py --limit 10 --output-dir /tmp/seo-sync-test` for a safe smoke test before a full sync.
- Run `python3 scripts/organize_files.py <source_dir> --target-dir references` to classify raw Markdown exports into the knowledge base.
- Run `python3 scripts/deduplicate_specialty.py --base-dir references` to remove files from `06-specialty` that already exist in other categories.

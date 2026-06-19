# seo-skill

[中文](README.md) | [English](README_EN.md)

Turn Google Search Central into a reusable, syncable, and locally citable SEO skill.

`seo-skill` is a knowledge-driven skill for AI agents that need reliable local references for Google SEO work. It mirrors Google Search Central English documentation into `references/` using paths that stay close to the official URL structure, so the agent can search, cite, and reuse local files when diagnosing indexing, crawling, structured data, traffic, and search appearance issues.

---

## Highlights

- Focus on Google SEO diagnosis for ranking drops, traffic loss, and indexing problems
- Target a `references/` layout that mirrors the official Google Search Central English URLs
- Ship with `search_kb.py` for fast local knowledge-base lookup
- Ship with `sync_google_search_central.py` for future automatic Google SEO doc syncs
- Make it easy to cite the relevant local file in `references/`

---

## Structure

```text
seo-skill/
├── SKILL.md
├── README.md
├── README_EN.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── references/
│   ├── fundamentals/
│   ├── appearance/
│   ├── crawling-indexing/
│   ├── monitor-debug/
│   ├── essentials/
│   └── specialty/
└── scripts/
    ├── search_kb.py
    ├── sync_google_search_central.py
    ├── organize_files.py
    └── deduplicate_specialty.py
```

---

## Sync Strategy

The goal for `references/` is no longer a manually maintained set of mixed-language filenames. Instead, it should mirror the current official Google Search Central English structure, so paths follow the source URLs as closely as possible. For example:

- `references/fundamentals/seo-starter-guide.md`
- `references/appearance/structured-data/product.md`
- `references/specialty/ecommerce/index.md`
- `references/specialty/international/localized-versions.md`

---

## Why This Exists

The hardest part of SEO work is often not getting advice, but keeping that advice grounded in stable source material. Official guidance is spread across many pages, the site structure changes over time, and local copies quickly become inconsistent or outdated.

This skill is meant to turn Google Search Central into a maintainable local mirror: directory names stay close to the official English paths, documentation can be resynced, and agent outputs can point back to concrete local files instead of relying on memory or ad hoc browsing.

---

## Installation

To let Codex auto-discover the skill, place this folder at:

```bash
${CODEX_HOME:-$HOME/.codex}/skills/seo-skill
```

If you only want to maintain the knowledge base locally, keeping the repository as-is is enough.

---

## Usage

Explicit invocation works well in skill-enabled agents:

```text
Use $seo-skill to diagnose why a group of pages stopped being indexed.
```

Example prompts:

```text
Use $seo-skill to analyze a ranking drop for product pages and prioritize the checks.
Use $seo-skill to explain how Product structured data should be implemented.
Use $seo-skill to review whether robots.txt, canonical tags, and sitemap setup conflict.
```

---

## Recommended Update Flow

When Google Search Central changes, prefer rerunning:

```bash
python3 scripts/sync_google_search_central.py
```

That regenerates `references/` from the latest official English paths and is more reliable than renaming or copying files by hand.

---

## Sources

- [Google Search Central](https://developers.google.com/search)
- Locally exported Google Search Central Markdown documents
- Repository-maintained category notes and troubleshooting patterns

---

## License

MIT

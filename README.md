# seo-skill

[中文](README.md) | [English](README_EN.md)

把 Google Search Central 官方文档整理成可复用、可同步、可引用的本地 SEO skill。

`seo-skill` 是一个面向 AI Agent 的 Google SEO 知识型 skill。它把 Google Search Central 的英文文档按官方 URL 结构镜像到本地 `references/`，让 agent 在排查收录、抓取、结构化数据、流量波动和搜索展现问题时，可以直接搜索、引用和复用本地资料。

---

## 特性

- 聚焦 Google SEO 诊断，覆盖排名波动、流量下滑、收录异常等常见问题
- `references/` 目标结构对齐 Google Search Central 官方英文 URL
- 自带 `search_kb.py`，可从本地知识库快速搜索相关文档
- 自带 `sync_google_search_central.py`，方便后续自动同步 Google SEO 官方文档
- 输出建议时可直接引用 `references/` 中的本地文件路径

---

## 目录结构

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

## 同步策略

`references/` 现在的目标不是手工维护一套中文命名文件，而是镜像 Google Search Central 当前官方英文文档结构。也就是说，目录名和文件名会尽量跟随官方 URL，例如：

- `references/fundamentals/seo-starter-guide.md`
- `references/appearance/structured-data/product.md`
- `references/specialty/ecommerce/index.md`
- `references/specialty/international/localized-versions.md`

---

## 为什么做这个

SEO 工作最麻烦的往往不是“没有建议”，而是建议缺少稳定依据。官方文档分散在不同页面，命名和层级也会随着官网调整而变化，久而久之，本地资料就容易过时、混乱、难引用。

这个 skill 的目标，是把 Google Search Central 变成一个可以长期维护的本地镜像知识库：目录结构尽量贴近官方英文路径，文档可以重新同步，agent 输出时也能回指到明确的本地文件，而不是依赖零散记忆或临时搜索结果。

---

## 安装

如果要让 Codex 自动发现这个 skill，把整个目录放到：

```bash
${CODEX_HOME:-$HOME/.codex}/skills/seo-skill
```

如果你只是想在本地维护或二次整理知识库，直接保留当前仓库结构即可。

---

## 使用方式

在支持 skill 的 agent 中，可以显式调用：

```text
Use $seo-skill to diagnose why a group of pages stopped being indexed.
```

也可以直接提中文需求：

```text
请用 $seo-skill 分析产品详情页收录下降的原因，并给出排查优先级。
请用 $seo-skill 检查 Product 结构化数据应该怎么补全。
请用 $seo-skill 解释 robots.txt、canonical 和 sitemap 是否互相冲突。
```

---

## 自动同步建议

后续如果 Google Search Central 更新了文档，优先直接重跑：

```bash
python3 scripts/sync_google_search_central.py
```

这样 `references/` 会按最新官方英文路径重新生成，比手动改文件名或逐篇复制更稳定。

---

## 数据来源

- [Google Search Central](https://developers.google.com/search)
- 本地导出的 Google Search Central 相关 Markdown 文档
- 仓库内补充的分类说明和常见问题诊断模式

---

## License

MIT

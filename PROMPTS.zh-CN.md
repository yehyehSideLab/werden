# PROMPTS.zh-CN.md · 复制给你的 AI Agent 的数据接入指令集（中文版）

[English Prompts (PROMPTS.md)](PROMPTS.md) | **简体中文**

不需要手写复杂的格式转换脚本。用 **Claude Code / Codex / Cursor / Antigravity / Windsurf** 打开本仓库后，按你的场景复制下方任一 Prompt（把方括号 `[...]` 改成你的本机路径和名字），Agent 会自动读取仓库内的 `AGENTS.zh-CN.md` / `AGENTS.md` 数据契约完成清洗、打标、转图与校验。

---

## Prompt 1：冷启动定制（扫描我的笔记，定制专属名字与分类体系）

```text
请先阅读本仓库根目录的 AGENTS.zh-CN.md，理解整套搭建逻辑与数据契约。

我想把这个个人笔记本的左上角署名设为「[改成你自己的署名]」（默认语言设为中文 `defaultLocale: "zh"`）并完成初始化：
1. 请只读扫描我本机的存量笔记目录：`[例如 ~/Documents/ObsidianVault 或 ~/Downloads/Notion导出]`（不要修改原目录任何文件），分析我过去写得最多的主题分布。
2. 结合我的真实内容构成，向我提案一套 4~6 个一级主域 + 每个主域 4~5 个二级标签（2~6 个汉字）的 `_data/catalog.json` 分类方案。
3. 等我确认词表方案后，帮我更新 `kb.config.json` 和 `_data/catalog.json`，运行 `python3 _scripts/init_kb.py --name "[你的名字]" --lang zh --clean-demo` 清空内置演示数据并完成空库校验。
```

---

## Prompt 2：批量迁入长文笔记（Obsidian / Notion / 语雀 / 本地 Markdown 文件夹）

```text
请严格按照本仓库 AGENTS.md 第 3.1 节与第 4 节的规范，把我在 `[例如 ~/Documents/ObsidianVault]` 下的存量笔记批量迁入本仓库：

1. 原目录保持 100% 只读，跳过 `.obsidian`、`.trash`、空白页和纯模板文件。
2. 真实历史日期防呆：优先从原 YAML（date/created）、标题/文件名日期或文件最早修改时间提取 `YYYY-MM-DD`，绝对不要把历史旧笔记统一标成今天的日期。
3. 处理 Obsidian `![[图片]]` / Notion 相对图片路径与 32 位哈希后缀文件名清洗，通过 `_scripts/upload_assets.py` 统一压缩为 `site/assets/` 下的 WebP；并将文档间 `[[双链]]` 转换为相对路径 Markdown 链接。
4. 按 `_data/catalog.json` 词表补齐标准 YAML Frontmatter（`title`、`topic`、`type`、`depth`、`date`、`tags`），客观评估 `L0–L3` 内化层级。
5. 先给我看前 10 篇抽样预览；确认无误后执行全量迁入，并运行 `build_site.py`、`refresh_indexes.py` 与 `verify_release.py` 直到 `[VERIFY PASS]`。
```

---

## Prompt 3：接入碎片闪念与读书短评（Flomo 官方导出 ZIP / 微信读书 / 备忘录）

```text
请阅读本仓库 AGENTS.md 第 3.2 节的 `flomo/flomo_笔记.md` 格式契约。

我的碎片笔记导出文件在：`[例如 ~/Downloads/flomo@xxx.zip 或 ~/Downloads/微信读书笔记]`。
请帮我解析每条记录的时间戳（转为 `## YYYY-MM-DD HH:MM`）和原始 `#标签`，按时间倒序合并写入 `flomo/flomo_笔记.md`（若带本地图片则调用 `_scripts/upload_assets.py` 转为 WebP），完成后运行 `python3 _scripts/build_site.py && python3 _scripts/verify_release.py` 校验通过。
```

---

## Prompt 4：接入外部阅读与书签采集流（Readwise / Cubox / 浏览器书签 / RSS）

```text
请阅读本仓库 AGENTS.md 第 3.3 节关于 `_data/signals_snapshot.json.gz` 的数据契约。

我有一份外部收藏/高亮导出文件在：`[例如 ~/Downloads/readwise-export.csv 或 bookmarks.html]`。
请将其转换为 `_data/signals_snapshot.json.gz`（映射到 `_data/catalog.json` 合法的二级标签 `tag_ids`），完成后运行 `python3 _scripts/build_site.py && python3 _scripts/verify_release.py` 校验通过。
```

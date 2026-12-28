# PROMPTS.md · 复制给你的 AI Agent 的数据接入指令集

不需要手写复杂的格式转换脚本。用 **Claude Code / Codex / Cursor / Antigravity / Windsurf** 打开本仓库后，按你的场景复制下方任一 Prompt（把方括号 `[...]` 改成你的本机路径和名字），Agent 会自动读取仓库内的 `AGENTS.md` 数据契约完成清洗、打标、转图与校验。

---

## Prompt 1：冷启动定制（扫描我的笔记，定制专属名字与分类体系）

> 适合第一次使用：让 Agent 先看一眼你现有的笔记构成，把左上角改成你自己的个人署名，并为你量身定制 `_data/catalog.json` 的一级主域与二级标签。

```text
请先阅读本仓库根目录的 AGENTS.md，理解整套搭建逻辑与数据契约。

我想把这个个人笔记本的左上角署名设为「[改成你自己的署名]」并完成初始化：
1. 请只读扫描我本机的存量笔记目录：`[例如 ~/Documents/ObsidianVault 或 ~/Downloads/Notion导出]`（不要修改原目录任何文件），分析我过去写得最多的主题分布。
2. 结合我的真实内容构成，向我提案一套 4~6 个一级主域 + 每个主域 4~5 个二级标签（2~6 个汉字）的 `_data/catalog.json` 分类方案（如果默认的 01~05 已经很贴合我，也请指出哪些二级标签和 keywords 需要微调）。
3. 等我确认词表方案后，帮我更新 `kb.config.json` 和 `_data/catalog.json`，运行 `python3 _scripts/init_kb.py --name "[你的名字]" --clean-demo` 清空内置演示数据并完成空库校验。
```

---

## Prompt 2：批量迁入长文笔记（Obsidian / Notion / 语雀 / 本地 Markdown 文件夹）

> 适合将几百篇历史 Markdown、配图与双链一次性转化为时间轴上的 `L0–L3` 深度笔记。

```text
请严格按照本仓库 AGENTS.md 第 3.1 节与第 4 节的规范，把我在 `[例如 ~/Documents/ObsidianVault]` 下的存量笔记批量迁入本仓库：

1. 原目录保持 100% 只读，跳过 `.obsidian`、`.trash`、空白页和纯模板文件。
2. 真实历史日期防呆：优先从原 YAML（date/created）、标题/文件名日期或文件最早修改时间提取 `YYYY-MM-DD`，绝对不要把历史旧笔记统一标成今天的日期。
3. 内容与图片清洗：
   - 处理 Obsidian 的 `![[图片]]` / Notion 的相对图片路径（含 URL 编码和 32 位哈希后缀文件名清洗），通过 `_scripts/upload_assets.py` 统一压缩为 `site/assets/` 下的 WebP；
   - 将文档之间的 `[[双链]]` 尽量转换为指向迁入后相对路径的标准 Markdown 链接，以保留交叉引用活跃度。
4. 按 `_data/catalog.json` 词表为每篇笔记补齐标准 YAML Frontmatter（`title`、`topic`、`type`、`depth`、`date`、`tags`），客观评估 `L0–L3` 内化层级（只有真正的实战复盘或原创实证才标 `L3`）。
5. 先给我看前 10 篇的分类与日期抽样预览；确认无误后执行全量迁入，并运行 `build_site.py`、`refresh_indexes.py` 与 `verify_release.py` 直到 `[VERIFY PASS]`。
```

---

## Prompt 3：接入碎片闪念与读书短评（Flomo 官方导出 ZIP / 微信读书 / 备忘录）

> 适合将高频短文字与配图汇入首页最底轨的 `Flomo 随手记` 连续时间流。

```text
请阅读本仓库 AGENTS.md 第 3.2 节的 `flomo/flomo_笔记.md` 格式契约。

我的碎片笔记导出文件在：`[例如 ~/Downloads/flomo@xxx-20261228.zip 或 ~/Downloads/微信读书笔记]`。
请帮我写一个一次性解析脚本并执行：
1. 提取每条记录的精确时间戳（转为 `## YYYY-MM-DD HH:MM`）和原始 `#标签`（无标签的按语义补一个简短 `#标签`），按时间倒序（最新在最上）合并写入 `flomo/flomo_笔记.md`；
2. 若导出包内带有本地图片（如 Flomo 的 `file/` 目录），调用 `_scripts/upload_assets.py` 中的 `to_webp_bytes` 与 `store_blob` 转为 WebP 并替换图片链接；
3. 完成后运行 `python3 _scripts/build_site.py && python3 _scripts/verify_release.py` 校验通过。
```

---

## Prompt 4：接入外部阅读与书签采集流（Readwise / Cubox / 浏览器书签 / RSS）

> 适合把“看过/收藏过但不是自己写的”外部资料映射到时间轴下半轨浅色采集刻度，用来和上半轨个人原创形成「输入 vs 内化」对比。

```text
请阅读本仓库 AGENTS.md 第 3.3 节关于 `_data/signals_snapshot.json.gz` 的数据契约。

我有一份外部收藏/高亮导出文件在：`[例如 ~/Downloads/readwise-export.csv 或 bookmarks.html]`。
请将其中有价值的条目转换为 `_data/signals_snapshot.json.gz`：
1. 提取标题、原始收藏日期（`YYYY-MM-DD`）、来源渠道（`channel`）、原始链接（`url`）以及高亮摘录（放入 `evidences[].quote`）；
2. 根据标题和摘录内容，将其映射到本仓库 `_data/catalog.json` 对应的二级标签 `id`（`tag_ids`）；
3. 生成压缩快照后运行 `python3 _scripts/build_site.py && python3 _scripts/verify_release.py`，确保所有 `tag_ids` 合法且在时间轴下半轨正常渲染。
```

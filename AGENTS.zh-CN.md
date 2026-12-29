# AGENTS.zh-CN.md · 仓库搭建逻辑与数据转换契约（中文版）

[English Contract (AGENTS.md)](AGENTS.md) | **简体中文**

当用户要求你将他们的历史笔记（Obsidian、Notion、语雀、Flomo、微信读书、书签/Readwise 等）接入本仓库，或要求定制他们自己的知识库时，**请先完整阅读本文件（或根目录 `AGENTS.md`）**，严格按以下 4 类目标数据契约执行转换，并在每次改动后运行确定性校验门禁。

---

## 1. 核心架构原理

本系统是一个**零数据库、纯文本事实源（Markdown + JSON）、时间轴优先**的个人认知仓库。所有异构输入数据最终只转化为 **4 种标准落盘形态**，由 `python3 _scripts/build_site.py` 单次静态编译为 `site/` 前端：

| 数据形态 | 仓库落盘路径 | 适用原始素材 | 在界面上的视觉映射 |
|---|---|---|---|
| **① 主域深度笔记** | `01_xxx/<子目录>/*.md`（主目录由 `_data/catalog.json` 定义） | Obsidian / Notion / 语雀 / 本地 `.md` / 读书长文 / 项目复盘 | 时间轴各主域轨道上的**上半轨实心高度柱**（柱高对应 `L0–L3` 内化度，Top 5% 活跃作品带圆点）+「全知识库」卡片 |
| **② Flomo 闪念时间流** | `flomo/flomo_笔记.md`（单文件倒序流）或 `flomo/notes/*.md` | Flomo 官方导出 HTML+ZIP / 微信读书短评 / Apple Notes 碎片 / 日常随想 | 时间轴最底轨 **`Flomo 随手记`** 彩色刻度流 + 全知识库「随手记」分类 |
| **③ 当前关注问题单** | `flomo/当前思考的问题.md` | 用户近期持续追踪的研究问题清单 | 顶栏右上角 **`当前关注 →`** 一键滑出抽屉 |
| **④ 外部采集流（可选）** | `_data/signals_snapshot.json.gz`（Gzip JSON） | Readwise / Cubox / 浏览器书签 HTML / RSS / 播客或网页摘要收藏 | 时间轴各主域轨道上的**下半轨细密浅色采集刻度** |

---

## 2. 全局配置与分类词表契约

- `kb.config.json`：`ownerName`（左上角个人署名）、`defaultLocale`（`"zh"` 或 `"en"`，界面右上角亦支持随时一键切换）、`githubRepo`、`assets.mode`（默认 `"local"` 存入 `site/assets/<sha16>.webp`）。
- `_data/catalog.json`：支持 `1–10` 个一级主域（`depth: 1`），每个主域下建议 `3–6` 个二级标签（`depth: 2`，中文标签 `2–8` 字，英文标签 `2–22` 字符，同时支持 `name` 与 `name_en`）。

---

## 3. 主域笔记与历史日期防呆硬约束

每篇放入主域目录的 `.md` 顶部必须包含标准 YAML Frontmatter（`title`、`topic`、`type`、`depth`、`date`、`tags`）：
- `type`：`reading | practice | concept | thought | reference`
- `depth`：`L0`（原始摘录）| `L1`（结构化拆解）| `L2`（含个人判断边界与反例）| `L3`（真实实践/项目/实盘验证）
- **历史日期防呆**：必须优先从原 YAML、文件名日期、Notion `Created:` 行或源文件最早修改时间提取 `YYYY-MM-DD`，**严禁把存量旧文统一标成导入当天日期**；用户的原始导出目录必须保持 100% 只读。

---

## 4. 每次迁移/修改后的必跑校验门禁

```bash
python3 _scripts/upload_assets.py
python3 _scripts/build_site.py
python3 _scripts/refresh_indexes.py
python3 _scripts/verify_release.py
```

看到 `[VERIFY PASS]` 即代表 Schema、历史日期、词表引用与前端构建全部闭环通过。

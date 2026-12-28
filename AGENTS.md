# AGENTS.md · 仓库搭建逻辑与数据转换契约（供 AI Agent 自动读取）

当用户要求你将他们的历史笔记（Obsidian、Notion、语雀、Flomo、微信读书、书签/Readwise 等）接入本仓库，或要求定制他们自己的知识库时，**请先完整阅读本文件**，严格按以下 4 类目标数据契约执行转换，并在每次改动后运行确定性校验门禁。

---

## 1. 核心架构原理

本系统是一个**零数据库、纯文本事实源（Markdown + JSON）、时间轴优先**的个人认知仓库。所有异构输入数据最终只转化为 **4 种标准落盘形态**，由 `python3 _scripts/build_site.py` 单次静态编译为 `site/` 前端：

| 数据形态 | 仓库落盘路径 | 适用原始素材 | 在界面上的视觉映射 |
|---|---|---|---|
| **① 主域深度笔记** | `01_xxx/<子目录>/*.md`（主目录由 `_data/catalog.json` 定义） | Obsidian / Notion / 语雀 / 本地 `.md` / 读书长文 / 项目复盘 | 时间轴各主域轨道上的**上半轨实心高度柱**（柱高对应 `L0–L3` 内化度，Top 5% 活跃作品带圆点）+「全知识库」卡片 |
| **② Flomo 闪念时间流** | `flomo/flomo_笔记.md`（单文件倒序流）或 `flomo/notes/*.md` | Flomo 官方导出 HTML+ZIP / 微信读书短评 / Apple Notes 碎片 / 日常随想 | 时间轴最底轨 **`Flomo 随手记`** 彩色刻度流 + 全知识库「随手记」分类 |
| **③ 当前关注问题单** | `flomo/当前思考的问题.md` | 用户近期持续追踪的研究问题清单（手动或辅助整理） | 顶栏右上角 **`当前关注 →`** 一键滑出抽屉 |
| **④ 外部采集流（可选）** | `_data/signals_snapshot.json.gz`（Gzip JSON） | Readwise / Cubox / 浏览器书签 HTML / RSS / 播客或网页摘要收藏 | 时间轴各主域轨道上的**下半轨细密浅色采集刻度**（与个人原创产出形成投入产出对比；无此文件时自动隐藏采集计数） |

---

## 2. 全局配置与分类词表契约

### 2.1 个人署名与存储配置（`kb.config.json`）
- `ownerName`：独属于用户个人的署名或私密称呼（如 `"yehyeh"`），决定左上角署名位（页面内亦支持直接内联自定义）、网页标题、PWA 清单与索引抬头。不要使用商业化或产品化的品牌命名措辞。
- `githubRepo`：形如 `"username/repo"`（用于生成阅读抽屉右上角 `原档 ↗` 与 `编辑 ↗` 链接；未托管 GitHub 时留空 `""` 即可自动隐藏按钮）。
- `assets.mode`：默认 `"local"`（将本地图片压缩为 WebP 存入 `site/assets/<sha16>.webp`，零云配置）；仅在用户明确配置了 Google Cloud Storage 时设为 `"gcs"`。

### 2.2 双层分类词表（`_data/catalog.json`）
- **一级主域（`depth: 1`）**：支持 `1–10` 个主域。每个一级节点包含：
  ```json
  {
    "id": "kb.01",
    "depth": 1,
    "parent_id": null,
    "code": "01",
    "folder": "01_行为与认知",
    "name": "行为与认知",
    "definition": "一句话定义该主域覆盖的问题边界。"
  }
  ```
- **二级标签（`depth: 2`）**：每个一级主域下建议挂载 `3–6` 个二级标签。**硬约束：`name` 长度必须控制在 `2–8` 个字符（推荐 `2–6` 个汉字）**，以保证 D3 下钻轨道左侧标签不折行、不溢出：
  ```json
  {
    "id": "kb.01.behavior",
    "depth": 2,
    "parent_id": "kb.01",
    "name": "行为设计",
    "subfolder": "行为设计",
    "definition": "标签边界定义。",
    "keywords": ["习惯", "触发", "助推"]
  }
  ```

---

## 3. 四类数据的精确转换规范（Agent 执行准则）

### 3.1 转换「① 主域深度笔记」时的硬性规范
每篇放入主域目录的 `.md` 文件顶部必须包含以下 YAML Frontmatter：

```yaml
---
title: "笔记标题"
topic: "行为与认知"          # 对应一级主域的 name
type: concept               # 枚举: reading | practice | concept | thought | reference
depth: L2                   # 枚举: L0 | L1 | L2 | L3
date: "2024-08-15"          # YYYY-MM-DD（严禁把历史旧文全部填成导入当天日期！）
tags: ["行为设计", "博弈与决策"] # 1~3 个，必须严格来自 _data/catalog.json 中 depth=2 的 name
---
```

- **`depth`（内化度）判定标准**（禁止盲目全标 `L3`）：
  - `L0`：未经加工的原始摘录、剪藏、链接罗列或百字短记；
  - `L1`：对一本书、一篇文章或一个概念做了结构化拆解，但主要是复述原作者框架；
  - `L2`：包含作者本人的独立判断、适用边界、反例推演或跨领域连接；
  - `L3`：经过真实实践检验的原创产出（项目复盘、实证研究、设计方案、交易实盘总结、自研方法论）。
- **`type`（体裁）判定标准**：
  - `reading`（读书/精读拆解）、`practice`（实战项目/实盘复盘/作品产出）、`concept`（概念框架/方法论）、`thought`（个人随笔/独立思考）、`reference`（资料清单/速查索引）。
- **历史日期提取防呆（极其重要）**：
  - 时间轴可视化高度依赖真实创作时间。迁移历史笔记时，**必须按以下优先级提取真实历史日期**：
    1. 原 YAML 中的 `date` / `created` / `created_at` / `updated`；
    2. Notion 导出正文顶部的 `Created:` 属性行，或文件名中的日期（如 `2023-05-12_xxx.md`、`2404.md`）；
    3. 源文件的文件系统修改时间（`mtime` / `birthtime`）或原仓库 Git 首次提交时间；
  - **严禁**在未检查上述来源时把几百篇存量旧文统一打上今天的日期（会导致时间轴在今天挤成一根柱子，历史区间全空）。
- **专有语法与图片清洗**：
  - **严禁修改用户的原始导出目录**（原目录只读，转换结果写入本仓库对应主域目录）。
  - **Obsidian 双链语法**：将 `![[xxx.png|400]]` 转为标准 Markdown `![](相对路径)` 后调用 `python3 _scripts/upload_assets.py` 自动压缩为 `assets/<sha16>.webp`；将 `[[目标笔记|显示名]]` 转为指向仓库内对应 `.md` 相对路径的标准链接 `[显示名](../子目录/目标笔记.md)`（`build_site.py` 会自动解析库内互链并计入笔记活跃度得分！）。
  - **Notion 导出清洗**：剥离文件名和文件夹名末尾的 32 位十六进制 UUID（如 `产品思考 a1b2c3d4e5f6...md` → `产品思考.md`），解码 URL 编码的中文路径，并将顶部属性键值行转为上述 YAML Frontmatter。
  - **结构优先于截图**：纯文字流程图或表格优先保持原生 Markdown 表格与 ```mermaid 代码块（前端已内置 Mermaid 渲染与图片灯箱）。
  - 若单篇批量可直接复用现有分类器，也可直接调用：`python3 _scripts/archive_note.py <源.md或目录>`。

### 3.2 转换「② Flomo 闪念时间流」时的硬性规范
`flomo/flomo_笔记.md` 采用极简二级标题时间块格式（按时间**倒序**排列，最新在最前）：

```markdown
# Flomo 随手记

## 2025-11-03 21:40

#思考复盘 这里是第一条随手记正文，支持多段文本、列表与图片 `![](assets/xxxx.webp)`。

## 2025-10-19 09:15

#阅读摘录 这里是第二条随手记正文。
```

- Flomo 官方导出包为 `.zip`（内含 `xxx的笔记.html` 与 `file/` 图片文件夹）：用 Python `html.parser` 或 `BeautifulSoup` 提取每个 `.memo` 节点的 `.time`（转为 `## YYYY-MM-DD HH:MM`）、`.content` HTML 段落（保留 `#标签`）与 `<img src="file/...">`（调用 `upload_assets.to_webp_bytes` + `upload_assets.store_blob` 转为 `assets/<sha16>.webp`）。

### 3.3 转换「④ 外部采集流（可选）」时的硬性规范
若用户有大量只读收藏（Readwise、Cubox、浏览器书签、播客单集摘要、RSS 剪藏）希望作为背景信息流对比，但不想混入个人原创笔记，将其打包写入 `_data/signals_snapshot.json.gz`（UTF-8 JSON 经 `gzip` 压缩）：

```json
{
  "generated_at": "2026-12-28",
  "signals": [
    {
      "id": "sig-0001",
      "title": "收藏文章或播客标题",
      "date": "2025-06-18",
      "channel": "Readwise",
      "basis": "partial_text",
      "url": "https://example.com/article",
      "archive_url": "",
      "path": "",
      "tag_ids": ["kb.03.agents"],
      "evidences": [
        {
          "tag_id": "kb.03.agents",
          "quote": "原文高亮摘录（可为空字符串）",
          "reason": "一句话摘要或收藏理由"
        }
      ]
    }
  ]
}
```
- `tag_ids` 中的每一项必须严格存在于 `_data/catalog.json` 的二级标签 `id` 中。

---

## 4. 每次迁移/修改后的必跑校验门禁

完成配置修改、清理演示数据（`python3 _scripts/init_kb.py --name <用户名> --clean-demo`）或批量导入数据后，**必须依次运行以下三条命令并确认全部零报错通过**：

```bash
python3 _scripts/upload_assets.py
python3 _scripts/build_site.py
python3 _scripts/refresh_indexes.py
python3 _scripts/verify_release.py
```

看到 `[VERIFY PASS]` 输出即代表所有 Frontmatter、分类词表映射、内部链接、外部采集快照与静态前端构建全部闭环就绪。

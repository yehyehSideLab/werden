# 独属于个人的认知时间轴笔记本（Personal Knowledge Timeline）

它不是一个对外包装的产品或品牌，而是**独属于你个人的思考留存与认知生长切片**——左上角的位置留给你自己的个人署名（支持在页面左上角直接点击自定义，或写入 `kb.config.json`）。底层没有任何数据库或黑盒服务，全部是**你本地拥有的纯文本 Markdown 与 JSON**，通过一次静态编译将分散各处的记录汇聚成一条可无级缩放、可下钻审视的 **1:1 像素级 D3 时间轴**。

---

## 一、底层搭建逻辑：异构数据如何转化为同一条时间轴？

无论你原先用 Obsidian、Notion、语雀、Flomo、微信读书还是 Readwise，迁移进来的本质都是**把原始素材归一化为 4 种纯文本数据形态**，再映射为时间轴上不同的视觉编码通道：

```mermaid
flowchart LR
  subgraph S["原始异构输入"]
    S1["长文笔记 (Obsidian / Notion / 语雀)"]
    S2["碎片闪念 (Flomo HTML包 / 微信读书短评)"]
    S3["近期核心追问 (手写问题单)"]
    S4["外部阅读收藏 (Readwise / 书签 / RSS)"]
  end

  subgraph M["仓库内 4 类纯文本事实源"]
    M1["① 01..05 主域 .md<br/>(YAML: type + depth L0-L3 + tags)"]
    M2["② flomo/flomo_笔记.md<br/>(## YYYY-MM-DD HH:MM 倒序流)"]
    M3["③ flomo/当前思考的问题.md"]
    M4["④ _data/signals_snapshot.json.gz<br/>(可选：外部采集快照)"]
  end

  subgraph V["前端视觉映射 (build_site.py 编译)"]
    V1["各主域轨道【上半轨】实心柱<br/>柱高 = L0~L3 内化度 · 圆点 = Top 5% 代表作"]
    V2["最底轨【Flomo 随手记】彩色连续刻度"]
    V3["顶栏右上角【当前关注 →】滑出抽屉"]
    V4["各主域轨道【下半轨】细密采集刻度<br/>一眼对比『看了多少 vs 真正写出了多少』"]
  end

  S1 --> M1 --> V1
  S2 --> M2 --> V2
  S3 --> M3 --> V3
  S4 --> M4 --> V4
```

### 关键转化与技术设计细节

1. **内化度分层（`L0 → L3`）替代扁平收藏夹**：
   - `L0`（原始摘录）→ `L1`（结构化拆解他人框架）→ `L2`（写下自己的判断边界与跨界连接）→ `L3`（经过真实项目/实盘/实证检验的原创产出）。
   - 时间轴顶栏一键切到 **`L2+L3`** 或 **`L3`**，立刻滤除浅层摘录噪音，只看自己真正立得住的判断。
2. **客观活跃度自动计算（免手动打分）**：
   - `build_site.py` 在编译时自动统计每篇 `.md` 的 **Git 历史修订次数 + 库内双向引用链接数 + 篇幅与图表密度 + 内化层级**，自动标出 Top 5% 核心代表作。
3. **文图分离与自动 WebP 压缩（`upload_assets.py`）**：
   - 流程图与对比表优先使用原生 Markdown 表格与 `mermaid` 代码块（全文可检索、深浅色自适应）；
   - 必须保留的实拍图/截图自动缩放压缩为 `site/assets/<sha16>.webp`（默认零云配置；重度图片库可在 `kb.config.json` 切换为 GCS 云桶直读）。
4. **冷启动 + TF-IDF 质心自动归档（`auto_classify.py`）**：
   - 空库冷启动阶段依托 `_data/catalog.json` 中的标签定义与 `keywords` 自动分类；语料积累后自动计算全库 TF-IDF 质心向量，日常新写一篇 `.md` 拖进归档框即可免手动打标入库。

---

## 二、最简接入方式：直接让你的 AI Agent 帮你迁移

既然底层是完全透明的 Markdown 与 JSON，**你不需要折腾脆弱的第三方格式转换器**。本仓库根目录已内置两份专为编码 Agent（Claude Code / Codex / Cursor / Antigravity / Windsurf）准备的规范文件：

- **[AGENTS.md](AGENTS.md)**：写给 Agent 自动读取的**精确数据契约与防呆门禁**（包含 YAML 字段枚举、防止把几百篇旧笔记全部打上今天日期的「历史日期提取优先级」、Obsidian/Notion/Flomo 专有语法清洗规则、以及必跑的 `verify_release.py` 校验命令）。
- **[PROMPTS.md](PROMPTS.md)**：4 段开箱即用的 **复制粘贴 Prompts**：
  1. **冷启动定制**：让 Agent 先扫描你现有的笔记主题，写上你的个人署名，并定制贴合你真实关注领域的 `_data/catalog.json`；
  2. **存量长文批量迁入**：将 Obsidian / Notion / 语雀文件夹无损清洗转入主域 `.md` + WebP；
  3. **碎片闪念接入**：将 Flomo 官方导出的 HTML+图片 ZIP 或读书短评合入 `flomo/flomo_笔记.md`；
  4. **外部采集流接入**：将 Readwise / Cubox / 浏览器书签转为 `_data/signals_snapshot.json.gz` 下半轨背景刻度。

### 三步跑通你的个人实例

> **隐私建议**：由于 GitHub 规定公开仓库被 `Fork` 后的副本强制也是公开的，建议使用本仓库右上角的 **`Use this template → Create a new repository`**（或本地 `git clone` 后推到你新建的 **`Private` 私有仓库**），确保你后续导入的个人笔记与闪念仅自己可见。

1. **基于模板创建你的私有仓库，并在 Agent 工具中打开本地目录**；
2. 打开 **[PROMPTS.md](PROMPTS.md)**，复制 **Prompt 1** 与 **Prompt 2**（填入你自己的名字与本地笔记路径）发给你的 Agent；
   - *若想先改上自己的个人署名并清空演示样本，也可直接在页面左上角点击署名旁 `✎` 自定义，或终端运行*：
     ```bash
     python3 _scripts/init_kb.py --name "你的署名" --clean-demo
     ```
3. **日常本地写作归档 & 免费线上发布**：
   - 本地启动实时服务（支持网页端拖拽 `.md` 自动打标与 `⌘+Enter` 直写闪念）：
     ```bash
     python3 _scripts/desktop_server.py
     # 浏览器打开 http://127.0.0.1:8765
     ```
   - 推送到你的 GitHub 仓库，在 **Settings → Pages → Source** 选择 **`GitHub Actions`**，内置的 [deploy-pages.yml](.github/workflows/deploy-pages.yml) 每次 `git push` 都会自动编译并更新你的线上网页。

---

## 三、目录结构速览

```text
├── AGENTS.md                   # 供 AI Agent 自动读取的 4 类数据契约与迁移防呆规范
├── PROMPTS.md                  # 4 个直接复制给 Agent 的定制与数据迁移 Prompts
├── kb.config.json              # 个人配置：左上角个人署名 (ownerName)、GitHub 仓库、图片存储模式
├── _data/
│   ├── catalog.json            # 双层分类词表（1~10 个一级主域 × 2~6 字二级标签）
│   └── signals_snapshot.json.gz# （可选）外部阅读/书签采集流快照
├── 01_思考与心智/ .. 05_生活与博物/ # 主域 Markdown 笔记与自动生成的 _index.md（内置 demo: true 模拟样本）
├── flomo/
│   ├── flomo_笔记.md            # ## YYYY-MM-DD HH:MM 倒序闪念流
│   ├── notes/                  # 归入随手记的独立短篇 .md
│   └── 当前思考的问题.md         # 顶栏「当前关注 →」对应问题单
└── _scripts/
    ├── init_kb.py              # 一键改名、建目录、清理演示样本 (--clean-demo)
    ├── archive_note.py         # 日常单篇/目录自动打标归档与直写 Flomo
    ├── auto_classify.py        # 词表锚点 + TF-IDF 质心混合自动分类器
    ├── upload_assets.py        # 本地图片自动转 WebP（默认存入 site/assets/）
    ├── build_site.py           # 静态前端编译器（生成 site/）
    ├── desktop_server.py       # 本机 127.0.0.1:8765 归档服务
    └── verify_release.py       # 确定性门禁（Agent 迁移完必跑，确保 Schema 100% 合法）
```

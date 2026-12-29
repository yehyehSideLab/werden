#!/usr/bin/env python3
"""Bilingual (EN + ZH) Cold-Start Safe Machine Classifier & Auto-Tagger (Dynamic Catalog + Hybrid Lexicon/TF-IDF).

Works seamlessly from Day 0 (0 notes in repo) for BOTH English and Chinese Markdown vaults:
  - Cold start (0..N notes): scores raw Markdown against `_data/catalog.json` `name` / `name_en`,
    `definition` / `definition_en`, and bilingual `keywords`.
  - Corpus growth: automatically builds TF-IDF centroids from existing Markdown notes (and optional signals snapshot)
    and blends corpus similarity with catalog keyword anchors.
  - Structural signals (word/character volume, headings, tables, Mermaid diagrams, empirical/book markers)
    infer `type` (`reading | practice | concept | thought | reference`) and `depth` (`L0..L3`).
"""
from __future__ import annotations
import collections, datetime, gzip, json, math, re, sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))
import kb_config

STOP_GRAMS = {
    "的了", "是在", "这个", "可以", "什么", "我们", "一个", "不是", "没有", "以及",
    "通过", "如果", "因为", "所以", "或者", "就是", "进行", "需要", "已经", "自己",
    "他们", "这种", "这些", "那些", "如何", "怎么", "其中", "作为", "成为", "不同",
    "主要", "核心", "问题", "部分", "第一", "第二", "第三", "第四", "第五",
}

STOP_WORDS_EN = {
    "the", "and", "for", "that", "this", "with", "from", "have", "are", "was", "were",
    "into", "your", "when", "what", "where", "which", "while", "will", "would", "could",
    "should", "about", "after", "before", "between", "under", "over", "more", "most",
    "some", "such", "than", "then", "them", "they", "their", "there", "these", "those",
    "only", "also", "just", "very", "even", "much", "many", "each", "every", "other",
    "using", "used", "make", "made", "does", "done", "been", "being", "through", "across",
}


def split_fm(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        parts = text.split("\n---\n", 1)
        if len(parts) == 2:
            return parts[0][4:], parts[1]
    return "", text


def parse_fm(fm_text: str) -> dict:
    d: dict = {}
    for line in fm_text.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if v.startswith("[") and v.endswith("]"):
            try:
                d[k] = json.loads(v)
            except ValueError:
                d[k] = []
        elif v.startswith('"') and v.endswith('"'):
            try:
                d[k] = json.loads(v)
            except ValueError:
                d[k] = v.strip('"')
        else:
            d[k] = v
    return d


def extract_terms(text: str) -> collections.Counter:
    cleaned = re.sub(r"```[\s\S]*?```", " ", text.lower())
    cleaned = re.sub(r"https?://\S+", " ", cleaned)
    cnt: collections.Counter = collections.Counter()
    for w in re.findall(r"[a-z][a-z0-9_-]{2,22}", cleaned):
        if w not in STOP_WORDS_EN:
            cnt[w] += 1
    for run in re.findall(r"[\u4e00-\u9fff]{2,}", cleaned):
        for i in range(len(run) - 1):
            bg = run[i : i + 2]
            if bg not in STOP_GRAMS:
                cnt[bg] += 1
    return cnt


def effective_unit_volume(body: str) -> int:
    """Comparable information volume across Chinese (chars) and English (~3.2 effective chars per word)."""
    cjk = len(re.findall(r"[\u4e00-\u9fff]", body))
    en_words = len(re.findall(r"[A-Za-z0-9_'-]+", body))
    return cjk + int(en_words * 3.4)


class CorpusClassifier:
    def __init__(self) -> None:
        self.catalog = kb_config.load_catalog()
        self.roots = [t for t in self.catalog["tags"] if t.get("depth") == 1]
        self.leaves = [t for t in self.catalog["tags"] if t.get("depth") == 2]
        self.root_by_id = {r["id"]: r for r in self.roots}
        self.leaf_by_name: dict[str, dict] = {}
        for t in self.leaves:
            self.leaf_by_name[t["name"]] = t
            if t.get("name_en"):
                self.leaf_by_name[t["name_en"]] = t
        self.leaf_by_id = {t["id"]: t for t in self.leaves}
        self.domain_folders = kb_config.get_domain_folders(self.catalog)
        self.root_folder_map = {rtid: (fd, lbl) for fd, lbl, rtid in self.domain_folders}

        self.doc_freq: collections.Counter = collections.Counter()
        self.tag_term_tf: dict[str, collections.Counter] = {t["name"]: collections.Counter() for t in self.leaves}
        self.total_docs = 0
        self.tag_centroids: dict[str, dict[str, float]] = {}
        self._fit()

    def _fit(self) -> None:
        for t in self.leaves:
            seed_txt = " ".join([
                t["name"],
                t.get("name_en", ""),
                t.get("definition", ""),
                t.get("definition_en", ""),
                " ".join(t.get("keywords", [])),
            ])
            terms = extract_terms(seed_txt)
            self.total_docs += 1
            for k, v in terms.items():
                self.doc_freq[k] += 1
                self.tag_term_tf[t["name"]][k] += v * 3

        for folder, _, _ in self.domain_folders:
            fdir = ROOT / folder
            if not fdir.exists():
                continue
            for p in fdir.rglob("*.md"):
                if p.name == "_index.md":
                    continue
                raw = p.read_text(encoding="utf-8", errors="ignore")
                fm_raw, body = split_fm(raw)
                meta = parse_fm(fm_raw)
                canonical_tags = []
                for tg in (meta.get("tags") or []):
                    if tg in self.leaf_by_name:
                        canonical_tags.append(self.leaf_by_name[tg]["name"])
                if not canonical_tags:
                    continue
                terms = extract_terms(f"{meta.get('title', p.stem)} {body[:5000]}")
                self.total_docs += 1
                for k in terms:
                    self.doc_freq[k] += 1
                for tg in canonical_tags:
                    self.tag_term_tf[tg].update(terms)

        snap_path = kb_config.find_signals_snapshot()
        if snap_path and snap_path.exists():
            try:
                sz = json.loads(gzip.decompress(snap_path.read_bytes()).decode("utf-8"))
                for s in sz.get("signals", []):
                    t_names = [self.leaf_by_id[tid]["name"] for tid in (s.get("tag_ids") or []) if tid in self.leaf_by_id]
                    if not t_names:
                        continue
                    ev_txt = " ".join(f"{e.get('quote', '')} {e.get('reason', '')}" for e in (s.get("evidences") or [])[:2])
                    terms = extract_terms(f"{s.get('title', '')} {ev_txt}")
                    self.total_docs += 1
                    for k in terms:
                        self.doc_freq[k] += 1
                    for tg in t_names:
                        self.tag_term_tf[tg].update(terms)
            except Exception:
                pass

        n_docs = max(1, self.total_docs)
        for tg_name, tf_cnt in self.tag_term_tf.items():
            vec: dict[str, float] = {}
            for term, freq in tf_cnt.most_common(220):
                idf = math.log((n_docs + 1.0) / (self.doc_freq[term] + 1.0)) + 1.0
                vec[term] = (1.0 + math.log(freq)) * idf
            norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
            self.tag_centroids[tg_name] = {k: v / norm for k, v in vec.items()}

    def classify(self, raw_md: str, filename_hint: str = "") -> dict:
        fm_raw, body = split_fm(raw_md)
        existing = parse_fm(fm_raw)

        title = str(existing.get("title") or "").strip()
        if not title:
            for ln in body.splitlines()[:12]:
                if ln.startswith("# "):
                    title = ln[2:].strip()
                    break
        if not title:
            title = Path(filename_hint or "Untitled Note").stem.replace("_", " ")

        full_low = f"{title}\n{body}".lower()
        doc_terms = extract_terms(f"{title} {title} {body[:8000]}")
        n_docs = max(1, self.total_docs)
        doc_vec: dict[str, float] = {}
        for term, freq in doc_terms.items():
            idf = math.log((n_docs + 1.0) / (self.doc_freq[term] + 1.0)) + 1.0
            doc_vec[term] = (1.0 + math.log(freq)) * idf
        d_norm = math.sqrt(sum(v * v for v in doc_vec.values())) or 1.0
        doc_vec = {k: v / d_norm for k, v in doc_vec.items()}

        scores: list[tuple[float, str]] = []
        for t in self.leaves:
            tname = t["name"]
            tname_en = (t.get("name_en") or "").lower()
            centroid = self.tag_centroids.get(tname, {})
            cos = sum(val * centroid.get(term, 0.0) for term, val in doc_vec.items())
            kw_hits = 0.0
            if tname.lower() in full_low or (tname_en and tname_en in full_low):
                kw_hits += 0.35
            for kw in t.get("keywords", []):
                kl = kw.lower()
                if kl and kl in full_low:
                    kw_hits += 0.16 if kl in title.lower() else 0.08
            scores.append((cos + min(0.75, kw_hits), tname))

        scores.sort(reverse=True)
        existing_valid = []
        for tg in (existing.get("tags") or []):
            if tg in self.leaf_by_name:
                existing_valid.append(self.leaf_by_name[tg]["name"])
        if existing_valid:
            chosen_tags = list(dict.fromkeys(existing_valid))[:3]
        else:
            top_score = scores[0][0] if scores else 0.0
            chosen_tags = [scores[0][1]] if scores else [self.leaves[0]["name"]]
            for sc, nm in scores[1:3]:
                if sc >= max(0.12, top_score * 0.58):
                    chosen_tags.append(nm)

        primary_leaf = self.leaf_by_name[chosen_tags[0]]
        root_tid = primary_leaf["parent_id"]
        folder, domain_label = self.root_folder_map.get(root_tid, self.domain_folders[0][:2])
        subfolder = primary_leaf.get("subfolder") or primary_leaf["name"]

        clean_chars = len(re.sub(r"\s+", "", body))
        eff_vol = effective_unit_volume(body)
        headings = len(re.findall(r"^#{1,3}\s+", body, flags=re.M))
        has_table_or_diagram = ("|---" in body) or ("```mermaid" in body) or ("![" in body)

        note_type = existing.get("type") if existing.get("type") in ("reading", "practice", "concept", "thought", "reference") else ""
        if not note_type:
            if any(k in full_low for k in ("读书笔记", "拆解笔记", "精读", "全书", "章节", "《", "book notes", "chapter", "reading notes", "paper notes")):
                note_type = "reading"
            elif any(k in full_low for k in ("实盘", "复盘", "项目实战", "作品集", "实测", "调研报告", "设计方案", "postmortem", "benchmark", "experiment", "field test", "shipped", "retrospective")):
                note_type = "practice"
            elif any(k in full_low for k in ("清单", "速查", "索引", "汇总", "书单", "checklist", "cheatsheet", "cheat sheet", "reference", "index")):
                note_type = "reference"
            elif eff_vol < 750 or headings <= 1:
                note_type = "thought"
            else:
                note_type = "concept"

        depth = existing.get("depth") if existing.get("depth") in ("L0", "L1", "L2", "L3") else ""
        if not depth:
            if note_type == "practice" and (eff_vol >= 900 or has_table_or_diagram):
                depth = "L3"
            elif eff_vol >= 1000 and (has_table_or_diagram or headings >= 3):
                depth = "L2"
            elif eff_vol >= 360 or headings >= 2:
                depth = "L1"
            else:
                depth = "L0"

        dt = str(existing.get("date") or "").strip()[:10]
        if not re.match(r"^\d{4}-\d{2}(-\d{2})?$", dt):
            dt = datetime.date.today().strftime("%Y-%m-%d")

        return {
            "title": title,
            "topic": domain_label,
            "folder": folder,
            "subfolder": subfolder,
            "type": note_type,
            "depth": depth,
            "tags": chosen_tags,
            "date": dt,
            "chars": clean_chars,
        }


_CACHED_CLF: CorpusClassifier | None = None


def classify_markdown(raw_md: str, filename_hint: str = "", refresh: bool = False) -> dict:
    global _CACHED_CLF
    if _CACHED_CLF is None or refresh:
        _CACHED_CLF = CorpusClassifier()
    return _CACHED_CLF.classify(raw_md, filename_hint=filename_hint)


def inject_frontmatter(raw_md: str, info: dict) -> str:
    fm_raw, body = split_fm(raw_md)
    old = parse_fm(fm_raw)
    lines = [
        "---",
        f"title: {json.dumps(info['title'], ensure_ascii=False)}",
        f"topic: {json.dumps(info['topic'], ensure_ascii=False)}",
        f"type: {info['type']}",
        f"depth: {info['depth']}",
        f"date: {json.dumps(info['date'], ensure_ascii=False)}",
        f"tags: {json.dumps(info['tags'], ensure_ascii=False)}",
    ]
    if old.get("demo") in (True, "true"):
        lines.append("demo: true")
    lines.append("---")
    return "\n".join(lines) + "\n\n" + body.lstrip()

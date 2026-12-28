"""Zero-dependency GitHub-Flavored Markdown -> HTML + TOC compiler for Atlas.
Supports:
- Fenced code blocks & Mermaid (` ```mermaid `)
- GFM pipe tables with horizontal scroll wrapper
- Headings + TOC extraction + `<a id="..."></a>` preservation
- Blockquotes & GitHub-style alerts (`[!NOTE]`, `[!IMPORTANT]`, etc.)
- Nested bullet/numbered lists & task checkboxes (`[x]` / `[ ]`)
- Reference-style links (`[id]: url`), angle-bracket URLs, internal `.md` link resolution
- GCS Cloud WebP figures with click-to-zoom lightbox
"""
import html, posixpath, re
from urllib.parse import unquote

GENERIC_ALT_RE = re.compile(
    r"^(?:image|img|pic|photo|screenshot|untitled|粘贴的图片|图片|\d+|[\da-f]{10,})(?:\.[a-z0-9]+)?$",
    re.I,
)

ALERT_LABELS = {
    "NOTE": ("备注", "note"),
    "TIP": ("提示", "tip"),
    "IMPORTANT": ("关键", "important"),
    "WARNING": ("注意边界", "warning"),
    "CAUTION": ("风险警示", "caution"),
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def split_table_row(line: str) -> list:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]
    cells = re.split(r"(?<!\\)\|", s)
    return [c.replace(r"\|", "|").strip() for c in cells]


def is_table_sep(line: str) -> bool:
    s = line.strip()
    if "|" not in s:
        return False
    cells = split_table_row(s)
    if not cells:
        return False
    return all(bool(re.match(r"^:?-{2,}:?$", c)) for c in cells)


def render_markdown(
    md_text: str,
    doc_rel_path: str = "",
    path_to_doc_id: dict = None,
    spielzeit_base_url: str = "",
) -> tuple:
    """Returns (rendered_html, toc_list)."""
    path_to_doc_id = path_to_doc_id or {}
    text = md_text.replace("\r\n", "\n").replace("\r", "\n")

    # 1. Collect reference-style links: [key]: url
    ref_links = {}
    kept_lines = []
    in_fence = False
    for line in text.split("\n"):
        if re.match(r"^\s*(`{3,}|~{3,})", line):
            in_fence = not in_fence
        if not in_fence:
            m_ref = re.match(r"^\s*\[([^\]]+)\]:\s*(\S+)(?:\s+[\"'(].*[\"'\)])?\s*$", line)
            if m_ref:
                ref_links[m_ref.group(1).strip().lower()] = m_ref.group(2).strip()
                continue
        kept_lines.append(line)

    lines = kept_lines
    toc = []
    sec_counter = 0

    def resolve_href(raw_url: str):
        u = raw_url.strip()
        if u.startswith("<") and u.endswith(">"):
            u = u[1:-1].strip()
        if not u:
            return "#", "", False
        if u.startswith(("http://", "https://", "mailto:")):
            return u, ' target="_blank" rel="noopener"', False
        if u.startswith("#"):
            return u, "", False

        # Split anchor
        path_part, _, frag = u.partition("#")
        dec_path = unquote(path_part)
        if doc_rel_path:
            base_dir = posixpath.dirname(doc_rel_path)
            norm = posixpath.normpath(posixpath.join(base_dir, dec_path))
        else:
            norm = posixpath.normpath(dec_path)

        if norm in path_to_doc_id:
            did = path_to_doc_id[norm]
            return f"#doc:{did}", f' class="md-internal" data-doc-id="{esc(did)}"', True

        if spielzeit_base_url:
            clean_norm = norm.lstrip("./")
            while clean_norm.startswith("../"):
                clean_norm = clean_norm[3:]
            full_u = f"{spielzeit_base_url}/{clean_norm}" + (f"#{frag}" if frag else "")
            return full_u, ' target="_blank" rel="noopener"', False

        return u, ' target="_blank" rel="noopener"', False

    def render_inline(s: str) -> str:
        # Protect inline code & explicit <a id="..."></a> / <br> tags using tokens
        tokens = []

        def save_tok(html_frag: str) -> str:
            idx = len(tokens)
            tokens.append(html_frag)
            return f"\x00TOK{idx}\x00"

        # Preserve <a id="..."></a> anchors
        s = re.sub(
            r'<a\s+id=["\']([^"\']+)["\']\s*>\s*</a>',
            lambda m: save_tok(f'<span id="{esc(m.group(1))}"></span>'),
            s,
            flags=re.I,
        )
        # Preserve <br> / <br/>
        s = re.sub(r"<br\s*/?>", lambda _: save_tok("<br/>"), s, flags=re.I)

        # Inline code spans
        s = re.sub(
            r"`([^`\n]+)`",
            lambda m: save_tok(f"<code>{esc(m.group(1))}</code>"),
            s,
        )

        # Images: ![alt](<url>) or ![alt](url)
        def repl_img(m):
            alt = m.group(1).strip()
            url = (m.group(2) or m.group(3) or "").strip()
            if url.startswith("<") and url.endswith(">"):
                url = url[1:-1].strip()
            href, _, _ = resolve_href(url) if not url.startswith(("http://", "https://")) else (url, "", False)
            cap = ""
            if alt and not GENERIC_ALT_RE.match(alt) and len(alt) <= 120:
                cap = f"<figcaption>{esc(alt)}</figcaption>"
            return save_tok(
                f'<figure class="md-fig"><img src="{esc(href)}" alt="{esc(alt)}" loading="lazy" data-zoom="1"/>{cap}</figure>'
            )

        s = re.sub(r"!\[([^\]]*)\]\((?:<([^>]+)>|([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?)\)", repl_img, s)

        # Inline HTML <img src="...">
        def repl_html_img(m):
            src_m = re.search(r'src=["\']([^"\']+)["\']', m.group(0), re.I)
            alt_m = re.search(r'alt=["\']([^"\']*)["\']', m.group(0), re.I)
            if not src_m:
                return ""
            src = src_m.group(1)
            alt = alt_m.group(1) if alt_m else ""
            return save_tok(
                f'<figure class="md-fig"><img src="{esc(src)}" alt="{esc(alt)}" loading="lazy" data-zoom="1"/></figure>'
            )

        s = re.sub(r"<img\b[^>]*>", repl_html_img, s, flags=re.I)

        # Standard links: [text](<url>) or [text](url)
        def repl_link(m):
            label = m.group(1)
            url = (m.group(2) or m.group(3) or "").strip()
            href, attrs, _ = resolve_href(url)
            inner = render_inline_formatting(esc(label))
            return save_tok(f'<a href="{esc(href)}"{attrs}>{inner}</a>')

        s = re.sub(r"\[([^\]]+)\]\((?:<([^>]+)>|([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?)\)", repl_link, s)

        # Reference links: [text][ref] or shorthand [ref]
        def repl_ref_link(m):
            label = m.group(1)
            ref = (m.group(2) or label).strip().lower()
            if ref not in ref_links:
                return m.group(0)
            href, attrs, _ = resolve_href(ref_links[ref])
            return save_tok(f'<a href="{esc(href)}"{attrs}>{esc(label)}</a>')

        s = re.sub(r"\[([^\]]+)\]\[([^\]]*)\]", repl_ref_link, s)

        def repl_short_ref(m):
            key = m.group(1).strip()
            low = key.lower()
            if low not in ref_links:
                return m.group(0)
            href, attrs, _ = resolve_href(ref_links[low])
            return save_tok(f'<a href="{esc(href)}" class="md-cite"{attrs}>[{esc(key)}]</a>')

        s = re.sub(r"\[([a-zA-Z0-9_-]{2,40})\]", repl_short_ref, s)

        # Bare URLs
        s = re.sub(
            r"(?<![\"'=(])(https?://[^\s<>)\]]+)",
            lambda m: save_tok(f'<a href="{esc(m.group(1))}" target="_blank" rel="noopener">{esc(m.group(1))}</a>'),
            s,
        )

        # Escape remaining raw text
        s = esc(s)
        s = render_inline_formatting(s)

        # Restore tokens
        for idx, frag in enumerate(tokens):
            s = s.replace(f"\x00TOK{idx}\x00", frag)
        return s

    def render_inline_formatting(escaped_s: str) -> str:
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped_s)
        s = re.sub(r"__(.+?)__", r"<strong>\1</strong>", s)
        s = re.sub(r"~~(.+?)~~", r"<del>\1</del>", s)
        s = re.sub(r"==(.+?)==", r"<mark>\1</mark>", s)
        s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
        return s

    out = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Blank line
        if not stripped:
            i += 1
            continue

        # Standalone <a id="..."></a> line
        m_anc = re.match(r'^<a\s+id=["\']([^"\']+)["\']\s*>\s*</a>$', stripped, re.I)
        if m_anc:
            out.append(f'<div id="{esc(m_anc.group(1))}"></div>')
            i += 1
            continue

        # Fenced code block
        m_fence = re.match(r"^(\s*)(`{3,}|~{3,})\s*([^\s`~]*)", line)
        if m_fence:
            fence_Marker = m_fence.group(2)
            lang = m_fence.group(3).strip().lower()
            i += 1
            buf = []
            while i < n:
                if re.match(rf"^\s*{re.escape(fence_Marker[0])}{{{len(fence_Marker)},}}\s*$", lines[i]):
                    i += 1
                    break
                buf.append(lines[i])
                i += 1
            code_raw = "\n".join(buf)
            if lang == "mermaid":
                out.append(f'<div class="mermaid-wrap"><pre class="mermaid">{esc(code_raw)}</pre></div>')
            else:
                lang_badge = f'<div class="code-lang">{esc(lang)}</div>' if lang else ""
                out.append(f'<div class="code-wrap">{lang_badge}<pre><code>{esc(code_raw)}</code></pre></div>')
            continue

        # Horizontal rule
        if re.match(r"^(?:-\s*){3,}$|^(?:\*\s*){3,}$|^(?:_\s*){3,}$", stripped):
            out.append("<hr/>")
            i += 1
            continue

        # Heading
        m_hd = re.match(r"^(#{1,6})\s+(.+?)\s*#*$", stripped)
        if m_hd:
            lvl = len(m_hd.group(1))
            raw_title = m_hd.group(2).strip()
            sec_counter += 1
            sec_id = f"sec-{sec_counter}"
            clean_toc = re.sub(r"[`*_~]+", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", raw_title)).strip()
            if lvl <= 3 and clean_toc:
                toc.append({"level": lvl, "id": sec_id, "text": clean_toc})
            out.append(f'<h{lvl} id="{sec_id}">{render_inline(raw_title)}</h{lvl}>')
            i += 1
            continue

        # GFM Table
        if "|" in stripped and i + 1 < n and is_table_sep(lines[i + 1]):
            headers = split_table_row(lines[i])
            seps = split_table_row(lines[i + 1])
            aligns = []
            for sp in seps:
                if sp.startswith(":") and sp.endswith(":"):
                    aligns.append("center")
                elif sp.endswith(":"):
                    aligns.append("right")
                else:
                    aligns.append("left")
            i += 2
            rows = []
            while i < n and "|" in lines[i].strip() and lines[i].strip() and not lines[i].strip().startswith(("#", "```", ">")):
                rows.append(split_table_row(lines[i]))
                i += 1
            ncols = len(headers)
            th_html = "".join(
                f'<th style="text-align:{aligns[c] if c < len(aligns) else "left"}">{render_inline(headers[c])}</th>'
                for c in range(ncols)
            )
            tb_rows = []
            for r in rows:
                cells = (r + [""] * ncols)[:ncols]
                td_html = "".join(
                    f'<td style="text-align:{aligns[c] if c < len(aligns) else "left"}">{render_inline(cells[c])}</td>'
                    for c in range(ncols)
                )
                tb_rows.append(f"<tr>{td_html}</tr>")
            out.append(
                f'<div class="table-wrap"><table><thead><tr>{th_html}</tr></thead><tbody>{"".join(tb_rows)}</tbody></table></div>'
            )
            continue

        # Blockquote / Alert
        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            first = bq_lines[0].strip() if bq_lines else ""
            m_al = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", first, re.I)
            if m_al:
                kind = m_al.group(1).upper()
                label, cls = ALERT_LABELS[kind]
                rest = ([m_al.group(2)] if m_al.group(2) else []) + bq_lines[1:]
                inner_html, _ = render_markdown("\n".join(rest), doc_rel_path, path_to_doc_id, spielzeit_base_url)
                out.append(f'<div class="md-alert md-alert-{cls}"><div class="md-alert-title">{label}</div>{inner_html}</div>')
            else:
                inner_html, _ = render_markdown("\n".join(bq_lines), doc_rel_path, path_to_doc_id, spielzeit_base_url)
                out.append(f"<blockquote>{inner_html}</blockquote>")
            continue

        # Lists (Unordered / Ordered / Nested)
        m_li = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", line)
        if m_li:
            list_items = []
            while i < n:
                cur = lines[i]
                if not cur.strip():
                    # Look ahead: if next non-empty line is indented list item, continue
                    if i + 1 < n and re.match(r"^(\s*)([-*+]|\d+\.)\s+", lines[i + 1]):
                        i += 1
                        continue
                    break
                m_cur = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", cur)
                if m_cur:
                    indent = len(m_cur.group(1).expandtabs(2))
                    ordered = m_cur.group(2).endswith(".")
                    content = m_cur.group(3)
                    list_items.append([indent, ordered, [content]])
                    i += 1
                elif list_items and (cur.startswith("  ") or cur.startswith("\t")):
                    list_items[-1][2].append(cur.strip())
                    i += 1
                else:
                    break

            # Render flat/nested list hierarchy cleanly
            def render_list_group(items):
                if not items:
                    return ""
                base_indent = items[0][0]
                is_ord = items[0][1]
                tag = "ol" if is_ord else "ul"
                li_chunks = []
                idx = 0
                while idx < len(items):
                    ind, _, text_parts = items[idx]
                    idx += 1
                    sub = []
                    while idx < len(items) and items[idx][0] > base_indent:
                        sub.append(items[idx])
                        idx += 1
                    joined = " ".join(text_parts)
                    # Task checkbox check
                    m_chk = re.match(r"^\[([ xX])\]\s+(.*)$", joined)
                    if m_chk:
                        checked = m_chk.group(1).lower() == "x"
                        box = f'<input type="checkbox" disabled {"checked" if checked else ""}/> '
                        body_html = box + render_inline(m_chk.group(2))
                        cls = ' class="task-li"'
                    else:
                        body_html = render_inline(joined)
                        cls = ""
                    sub_html = render_list_group(sub) if sub else ""
                    li_chunks.append(f"<li{cls}>{body_html}{sub_html}</li>")
                return f"<{tag}>{''.join(li_chunks)}</{tag}>"

            out.append(render_list_group(list_items))
            continue

        # Paragraph
        para = []
        while i < n:
            cur = lines[i]
            st = cur.strip()
            if not st:
                break
            if (
                re.match(r"^(#{1,6})\s+", st)
                or re.match(r"^(\s*)(`{3,}|~{3,})", cur)
                or st.startswith(">")
                or re.match(r"^(\s*)([-*+]|\d+\.)\s+", cur)
                or re.match(r"^(?:-\s*){3,}$|^(?:\*\s*){3,}$", st)
                or ("|" in st and i + 1 < n and is_table_sep(lines[i + 1]))
            ):
                break
            para.append(st)
            i += 1
        if para:
            joined_p = "<br/>".join(render_inline(p) for p in para)
            if joined_p.startswith('<figure class="md-fig">') and joined_p.endswith("</figure>") and "<br/>" not in joined_p:
                out.append(joined_p)
            else:
                out.append(f"<p>{joined_p}</p>")

    return "\n".join(out), toc

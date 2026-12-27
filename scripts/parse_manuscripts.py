#!/usr/bin/env python3
"""
Parse all 48 Enterprise Agentic AI Architecture .docx manuscripts into structured JSON,
clean semantic HTML, table-of-contents anchors, and optimized WebP figures.
"""
import glob
import html
import io
import json
import os
import re
import zipfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

SRC_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/2f589c62-8a2c-4f5e-9212-497982dff948/scratch/book_docx"
REPO_DIR = "/home/antigravity/satya-ai-guru/enterprise-agentic-ai-architecture"
FIG_DIR = os.path.join(REPO_DIR, "public/assets/figures")
DATA_DIR = os.path.join(REPO_DIR, "public/data/chapters")
SCRATCH_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/2f589c62-8a2c-4f5e-9212-497982dff948/scratch"

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

PARTS_META = [
    {"id": "front-matter", "roman": "Front Matter", "title": "Preface, Introduction & Book Blueprint", "short": "Front Matter"},
    {"id": "part-1", "roman": "Part I", "title": "Foundations of Enterprise Agentic AI", "short": "Foundations"},
    {"id": "part-2", "roman": "Part II", "title": "The Complete Enterprise Agentic AI Reference Architecture", "short": "Reference Architecture"},
    {"id": "part-3", "roman": "Part III", "title": "Prompt Engineering and Agent Development", "short": "Agent Development"},
    {"id": "part-4", "roman": "Part IV", "title": "Security, Governance, and Enterprise Readiness", "short": "Security & Governance"},
    {"id": "part-5", "roman": "Part V", "title": "AgentOps, LLMOps, and Production Engineering", "short": "AgentOps & LLMOps"},
    {"id": "part-6", "roman": "Part VI", "title": "The Complete LLM Observability Architecture", "short": "Observability"},
    {"id": "part-7", "roman": "Part VII", "title": "Evaluation Engineering: How Do We Know Agents Are Good?", "short": "Evaluation Engineering"},
    {"id": "part-8", "roman": "Part VIII", "title": "Measuring Agent Efficiency and Effectiveness", "short": "Efficiency & Effectiveness"},
    {"id": "part-9", "roman": "Part IX", "title": "Enterprise Agentic AI KPI Framework & Optimization", "short": "KPIs & Optimization"},
    {"id": "part-10", "roman": "Part X", "title": "Continuous Improvement and Learning Loops", "short": "Continuous Improvement"},
    {"id": "part-11", "roman": "Part XI", "title": "Building a Complete Enterprise Agentic Application", "short": "Reference Implementation"},
    {"id": "part-12", "roman": "Part XII", "title": "The Future of Enterprise Agentic Architecture", "short": "The Agentic Enterprise"},
    {"id": "back-matter", "roman": "Master Reference", "title": "Enterprise Observability & KPI Specification", "short": "Master Reference"},
]

def part_for_chapter(ch_num: int) -> str:
    if ch_num <= 4: return "part-1"
    if ch_num <= 9: return "part-2"
    if ch_num <= 13: return "part-3"
    if ch_num <= 16: return "part-4"
    if ch_num <= 20: return "part-5"
    if ch_num <= 25: return "part-6"
    if ch_num <= 30: return "part-7"
    if ch_num <= 33: return "part-8"
    if ch_num <= 38: return "part-9"
    if ch_num == 39: return "part-10"
    if ch_num <= 43: return "part-11"
    return "part-12"

def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return s[:64]

def render_runs(elem) -> str:
    parts = []
    for child in elem:
        tag = child.tag.split("}")[-1]
        if tag == "r":
            rpr = child.find("w:rPr", NS)
            is_bold = False
            is_italic = False
            is_code = False
            if rpr is not None:
                b = rpr.find("w:b", NS)
                if b is not None and b.attrib.get(f"{W}val", "true") not in ("0", "false"):
                    is_bold = True
                it = rpr.find("w:i", NS)
                if it is not None and it.attrib.get(f"{W}val", "true") not in ("0", "false"):
                    is_italic = True
                rf = rpr.find("w:rFonts", NS)
                if rf is not None:
                    fname = (rf.attrib.get(f"{W}ascii", "") + rf.attrib.get(f"{W}hAnsi", "")).lower()
                    if any(k in fname for k in ("courier", "consolas", "mono", "menlo", "fira code")):
                        is_code = True
            t_chunks = []
            for sub in child:
                stag = sub.tag.split("}")[-1]
                if stag == "t" and sub.text:
                    t_chunks.append(html.escape(sub.text))
                elif stag == "br":
                    t_chunks.append("<br/>")
                elif stag == "tab":
                    t_chunks.append(" ")
            text = "".join(t_chunks)
            if not text:
                continue
            if is_code:
                text = f"<code>{text}</code>"
            if is_bold:
                text = f"<strong>{text}</strong>"
            if is_italic:
                text = f"<em>{text}</em>"
            parts.append(text)
        elif tag == "hyperlink":
            inner = render_runs(child)
            if inner:
                parts.append(inner)
    return "".join(parts)

def plain_text(elem) -> str:
    return "".join(t.text for t in elem.findall(".//w:t", NS) if t.text).strip()

def is_mono_para(p) -> bool:
    runs = p.findall("w:r", NS)
    if not runs:
        return False
    mono_chars = 0
    total_chars = 0
    for r in runs:
        txt = "".join(t.text for t in r.findall("w:t", NS) if t.text)
        total_chars += len(txt)
        rf = r.find("w:rPr/w:rFonts", NS)
        if rf is not None:
            fn = (rf.attrib.get(f"{W}ascii", "") + rf.attrib.get(f"{W}hAnsi", "")).lower()
            if any(k in fn for k in ("courier", "consolas", "mono", "menlo")):
                mono_chars += len(txt)
    return total_chars > 0 and (mono_chars / total_chars) > 0.75

def save_webp(img_bytes: bytes, dest_path: str) -> tuple[int, int]:
    im = Image.open(io.BytesIO(img_bytes))
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGB")
    # Cap width at 1800px while preserving aspect ratio for sharp reading & fast web loads
    max_w = 1800
    if im.width > max_w:
        ratio = max_w / im.width
        im = im.resize((max_w, int(im.height * ratio)), Image.Resampling.LANCZOS)
    im.save(dest_path, "WEBP", quality=88, method=4)
    return im.width, im.height

def parse_one(path: str):
    fname = os.path.basename(path)
    m = re.search(r"Chapter_(\d+)", fname)
    if m:
        ch_num = int(m.group(1))
        doc_kind = "chapter"
        order = ch_num
        part_id = part_for_chapter(ch_num)
    elif "Preface" in fname:
        ch_num = 0
        doc_kind = "preface"
        order = -2
        part_id = "front-matter"
    elif "Blueprint" in fname:
        ch_num = -1
        doc_kind = "blueprint"
        order = -1
        part_id = "front-matter"
    else:
        ch_num = 99
        doc_kind = "reference"
        order = 99
        part_id = "back-matter"

    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
        rels = ET.fromstring(z.read("word/_rels/document.xml.rels"))
        rel_map = {el.attrib["Id"]: el.attrib["Target"] for el in rels}
        body = root.find("w:body", NS)
        children = list(body)

        # First pass: extract title, subtitle, part label
        title = ""
        subtitle = ""
        part_label = ""
        skip_indices = set()

        non_empty = []
        for idx, el in enumerate(children):
            tag = el.tag.split("}")[-1]
            if tag == "p":
                st_el = el.find(".//w:pStyle", NS)
                sname = st_el.attrib.get(f"{W}val", "Normal") if st_el is not None else "Normal"
                txt = plain_text(el)
                if txt:
                    non_empty.append((idx, sname, txt))
            if len(non_empty) >= 8:
                break

        if doc_kind == "chapter":
            for i, (idx, sname, txt) in enumerate(non_empty[:6]):
                if txt.upper().startswith("PART "):
                    part_label = txt
                    skip_indices.add(idx)
                elif re.match(r"^Chapter\s+\d+$", txt, re.I):
                    skip_indices.add(idx)
                elif sname == "Title" and not title:
                    title = txt
                    skip_indices.add(idx)
                    # Next non-empty Normal paragraph is subtitle
                    if i + 1 < len(non_empty) and non_empty[i + 1][1] == "Normal":
                        cand = non_empty[i + 1][2]
                        if len(cand) < 260:
                            subtitle = cand
                            skip_indices.add(non_empty[i + 1][0])
            if not title:
                title = f"Chapter {ch_num}"
            slug = f"chapter-{ch_num:02d}-{slugify(title)[:40]}"
            label = f"Chapter {ch_num}"
        elif doc_kind == "preface":
            title = "Preface and Introduction"
            subtitle = "Why Enterprise Agentic AI Architecture Matters — Scope, Principles, and How to Use This Book"
            part_label = "FRONT MATTER"
            slug = "00-preface-and-introduction"
            label = "Preface & Intro"
            for idx, sname, txt in non_empty[:4]:
                if "ENTERPRISE" in txt.upper() or "Designing, Building" in txt or txt == "Satya Gunampalli":
                    skip_indices.add(idx)
        elif doc_kind == "blueprint":
            title = "Enterprise Agentic AI Book Blueprint"
            subtitle = "Complete 12-Part Architectural Map, Chapter Objectives, and Cross-Cutting Design Matrix"
            part_label = "BOOK BLUEPRINT"
            slug = "00-book-blueprint"
            label = "Book Blueprint"
            for idx, sname, txt in non_empty[:4]:
                if "ENTERPRISE" in txt.upper() or "Designing, Building" in txt or txt == "Satya Gunampalli":
                    skip_indices.add(idx)
        else:
            title = "Master Reference: Enterprise Agentic AI Observability and KPI Model"
            subtitle = "A production measurement specification for agentic applications, LLM operations, evaluation, risk and business value"
            part_label = "MASTER REFERENCE"
            slug = "99-master-reference-kpi-model"
            label = "Master Reference"
            for idx, sname, txt in non_empty[:4]:
                if txt.upper() == "MASTER REFERENCE" or "Observability and KPI Model" in txt or "production measurement specification" in txt or txt == "Satya Gunampalli":
                    skip_indices.add(idx)

        html_parts = []
        toc = []
        figures = []
        learn_bullets = []
        summary_paras = []
        code_buf = []
        list_mode = None  # 'ul' or 'ol'
        in_learn = False
        in_summary = False
        fig_counter = 0
        pending_fig = None
        word_count = 0
        sec_counter = 0

        def flush_list():
            nonlocal list_mode
            if list_mode:
                html_parts.append(f"</{list_mode}>")
                list_mode = None

        def flush_code():
            nonlocal code_buf
            if code_buf:
                code_str = "\n".join(code_buf)
                html_parts.append(f'<pre class="code-block"><code>{html.escape(code_str)}</code></pre>')
                code_buf = []

        def flush_pending_fig(caption_text=None):
            nonlocal pending_fig
            if not pending_fig:
                return
            fig_info = pending_fig
            pending_fig = None
            cap = caption_text or fig_info["default_caption"]
            fig_info["caption"] = cap
            figures.append(fig_info)
            html_parts.append(
                f'<figure class="book-figure" data-fig-src="{fig_info["src"]}" data-fig-caption="{html.escape(cap, quote=True)}">'
                f'<img src="{fig_info["src"]}" alt="{html.escape(cap, quote=True)}" loading="lazy" width="{fig_info["width"]}" height="{fig_info["height"]}" />'
                f'<figcaption>{html.escape(cap)}</figcaption>'
                f'</figure>'
            )

        for idx, el in enumerate(children):
            if idx in skip_indices:
                continue
            tag = el.tag.split("}")[-1]

            if tag == "p":
                st_el = el.find(".//w:pStyle", NS)
                sname = st_el.attrib.get(f"{W}val", "Normal") if st_el is not None else "Normal"
                blips = el.findall(".//a:blip", NS)
                raw_txt = plain_text(el)

                # Image paragraph
                if blips:
                    flush_list()
                    flush_code()
                    flush_pending_fig()
                    for b in blips:
                        rid = b.attrib.get(f"{R}embed")
                        target = rel_map.get(rid, "")
                        media_path = f"word/{target}" if not target.startswith("word/") else target
                        if media_path in z.namelist():
                            fig_counter += 1
                            fig_fname = f"{slug}-fig-{fig_counter:02d}.webp"
                            dest = os.path.join(FIG_DIR, fig_fname)
                            w, h = save_webp(z.read(media_path), dest)
                            pending_fig = {
                                "id": f"{slug}-fig-{fig_counter:02d}",
                                "src": f"assets/figures/{fig_fname}",
                                "chapterSlug": slug,
                                "chapterLabel": label,
                                "chapterTitle": title,
                                "partId": part_id,
                                "width": w,
                                "height": h,
                                "default_caption": f"Figure {ch_num}.{fig_counter} — {title}" if ch_num > 0 and ch_num < 99 else f"Figure {fig_counter} — {title}",
                                "caption": "",
                            }
                    continue

                if sname == "Caption" and pending_fig:
                    flush_pending_fig(raw_txt)
                    continue

                if pending_fig:
                    flush_pending_fig()

                if not raw_txt:
                    continue

                word_count += len(raw_txt.split())

                # Code block paragraph
                if is_mono_para(el) and sname == "Normal":
                    flush_list()
                    code_buf.append(raw_txt)
                    continue
                else:
                    flush_code()

                if sname in ("Heading1", "Heading2", "Heading3", "Title"):
                    flush_list()
                    in_learn = "what you will learn" in raw_txt.lower()
                    in_summary = "chapter summary" in raw_txt.lower()
                    sec_counter += 1
                    anchor = f"sec-{sec_counter}-{slugify(raw_txt)[:36]}"
                    level = 2 if sname in ("Heading1", "Title") else (3 if sname == "Heading2" else 4)
                    if level in (2, 3):
                        toc.append({"id": anchor, "title": raw_txt, "level": level})
                    html_parts.append(f'<h{level} id="{anchor}">{html.escape(raw_txt)}</h{level}>')
                elif sname == "ListBullet":
                    if list_mode != "ul":
                        flush_list()
                        html_parts.append("<ul>")
                        list_mode = "ul"
                    if in_learn:
                        learn_bullets.append(raw_txt)
                    html_parts.append(f"<li>{render_runs(el)}</li>")
                elif sname == "ListNumber":
                    if list_mode != "ol":
                        flush_list()
                        html_parts.append("<ol>")
                        list_mode = "ol"
                    html_parts.append(f"<li>{render_runs(el)}</li>")
                else:
                    flush_list()
                    if in_summary and len(summary_paras) < 3:
                        summary_paras.append(raw_txt)
                    html_parts.append(f"<p>{render_runs(el)}</p>")

            elif tag == "tbl":
                flush_list()
                flush_code()
                flush_pending_fig()
                rows = el.findall("w:tr", NS)
                if not rows:
                    continue
                tbl_html = ['<div class="table-wrap"><table>']
                for r_idx, row in enumerate(rows):
                    cells = row.findall("w:tc", NS)
                    if r_idx == 0:
                        tbl_html.append("<thead><tr>")
                        for c in cells:
                            c_txt = " ".join(render_runs(p) for p in c.findall("w:p", NS) if plain_text(p))
                            word_count += len(plain_text(c).split())
                            tbl_html.append(f"<th>{c_txt}</th>")
                        tbl_html.append("</tr></thead><tbody>")
                    else:
                        tbl_html.append("<tr>")
                        for c in cells:
                            ps = [render_runs(p) for p in c.findall("w:p", NS) if plain_text(p)]
                            word_count += len(plain_text(c).split())
                            c_txt = "<br/>".join(ps)
                            tbl_html.append(f"<td>{c_txt}</td>")
                        tbl_html.append("</tr>")
                tbl_html.append("</tbody></table></div>")
                html_parts.append("".join(tbl_html))

        flush_list()
        flush_code()
        flush_pending_fig()

        read_mins = max(3, round(word_count / 230))
        chapter_obj = {
            "slug": slug,
            "order": order,
            "chapterNumber": ch_num if doc_kind == "chapter" else None,
            "kind": doc_kind,
            "label": label,
            "partId": part_id,
            "partLabel": part_label,
            "title": title,
            "subtitle": subtitle,
            "wordCount": word_count,
            "readingTimeMinutes": read_mins,
            "figureCount": len(figures),
            "learningObjectives": learn_bullets,
            "summary": " ".join(summary_paras)[:600] if summary_paras else subtitle,
            "toc": toc,
            "figures": figures,
            "pdfUrl": f"pdfs/{slug}.pdf",
            "html": "\n".join(html_parts),
        }

        out_path = os.path.join(DATA_DIR, f"{slug}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(chapter_obj, f, ensure_ascii=False)

        # Return compact metadata for index
        return {k: v for k, v in chapter_obj.items() if k != "html"}

def main():
    files = glob.glob(os.path.join(SRC_DIR, "*.docx"))
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(parse_one, files))
    results.sort(key=lambda x: x["order"])
    total_w = sum(r["wordCount"] for r in results)
    total_f = sum(r["figureCount"] for r in results)
    print(f"Parsed {len(results)} manuscripts | {total_w:,} total words | {total_f} WebP figures")
    with open(os.path.join(SCRATCH_DIR, "parsed_index.json"), "w", encoding="utf-8") as f:
        json.dump({"parts": PARTS_META, "chapters": results}, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    main()

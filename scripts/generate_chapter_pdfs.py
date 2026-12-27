#!/usr/bin/env python3
"""
Generate branded, publication-grade downloadable PDFs for all 49 documents
(Preface & Introduction, Book Blueprint, Chapters 1-46, Master Reference)
using headless Google Chrome via Playwright.
"""
import asyncio
import functools
import html
import http.server
import json
import os
import socketserver
import threading
from playwright.async_api import async_playwright

REPO_DIR = "/home/antigravity/satya-ai-guru/enterprise-agentic-ai-architecture"
PUBLIC_DIR = os.path.join(REPO_DIR, "public")
DATA_DIR = os.path.join(PUBLIC_DIR, "data")
CH_DIR = os.path.join(DATA_DIR, "chapters")
PDF_DIR = os.path.join(PUBLIC_DIR, "pdfs")

PDF_CSS = """
@page {
  size: Letter;
  margin: 0.72in 0.7in 0.78in 0.7in;
}
body {
  font-family: Georgia, 'Times New Roman', serif;
  color: #142436;
  font-size: 10.2pt;
  line-height: 1.58;
  margin: 0;
}
.pdf-cover-band {
  background: #0f223a;
  color: #faf7f0;
  padding: 20px 24px;
  border-radius: 8px;
  border-bottom: 4px solid #c78a3b;
  margin-bottom: 20px;
}
.pdf-brand-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255,255,255,0.18);
  padding-bottom: 10px;
  margin-bottom: 12px;
  font-family: system-ui, -apple-system, sans-serif;
  font-size: 8.5pt;
}
.pdf-author-chip {
  display: flex;
  align-items: center;
  gap: 8px;
}
.pdf-author-chip img {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  object-fit: cover;
  border: 1.5px solid #d9a156;
}
.pdf-logo {
  height: 22px;
  background: #ffffff;
  padding: 2px 6px;
  border-radius: 3px;
}
.pdf-part {
  font-family: system-ui, sans-serif;
  font-size: 8pt;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: #e2ad64;
  font-weight: 700;
}
.pdf-title {
  font-size: 20pt;
  font-weight: 700;
  line-height: 1.15;
  margin: 5px 0 6px;
  color: #ffffff;
}
.pdf-sub {
  font-size: 10pt;
  font-style: italic;
  color: #ccd9e7;
  margin: 0;
}
h2 {
  font-size: 13.5pt;
  color: #0f223a;
  margin: 18pt 0 7pt;
  padding-top: 6pt;
  border-top: 1px solid #d9d3c7;
  page-break-after: avoid;
}
h3 {
  font-family: system-ui, sans-serif;
  font-size: 11pt;
  color: #166f7d;
  margin: 14pt 0 5pt;
  page-break-after: avoid;
}
h4 {
  font-family: system-ui, sans-serif;
  font-size: 10pt;
  color: #17365d;
  margin: 11pt 0 4pt;
  page-break-after: avoid;
}
p { margin: 0 0 8pt; text-align: left; }
ul, ol { margin: 0 0 9pt; padding-left: 18pt; }
li { margin-bottom: 3.5pt; }
code {
  font-family: ui-monospace, Menlo, monospace;
  font-size: 8.5pt;
  background: #f2eee6;
  padding: 1px 4px;
  border-radius: 3px;
  color: #145e6b;
}
pre.code-block {
  font-family: ui-monospace, Menlo, monospace;
  font-size: 8pt;
  background: #0f223a;
  color: #edf2f7;
  padding: 10px 12px;
  border-radius: 6px;
  white-space: pre-wrap;
  word-break: break-word;
  page-break-inside: avoid;
}
pre.code-block code { background: transparent; color: inherit; padding: 0; }
.table-wrap { margin: 10pt 0 12pt; }
table {
  width: 100%;
  border-collapse: collapse;
  font-family: system-ui, -apple-system, sans-serif;
  font-size: 8.3pt;
  line-height: 1.4;
}
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
thead th {
  background: #17365d;
  color: #ffffff;
  text-align: left;
  padding: 6px 8px;
  font-weight: 700;
}
tbody td {
  padding: 5.5px 8px;
  border: 1px solid #dcd6ca;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #faf8f3; }
figure.book-figure {
  margin: 12pt 0;
  padding: 8px;
  border: 1px solid #dcd6ca;
  border-radius: 6px;
  background: #faf8f3;
  text-align: center;
  page-break-inside: avoid;
}
figure.book-figure img {
  width: auto;
  height: auto;
  max-width: 100%;
  max-height: 4.3in;
  object-fit: contain;
  display: block;
  margin: 0 auto;
  background: #ffffff;
}
figure.book-figure figcaption {
  font-family: system-ui, sans-serif;
  font-size: 8.2pt;
  color: #46586b;
  margin-top: 6px;
  line-height: 1.38;
}
.pdf-section-box {
  margin-top: 18pt;
  padding: 14px 16px;
  border: 1px solid #cfc7b8;
  border-radius: 8px;
  background: #faf8f3;
  page-break-inside: avoid;
}
.quiz-item {
  margin-bottom: 10pt;
  padding-bottom: 8pt;
  border-bottom: 1px dashed #d7d0c3;
  page-break-inside: avoid;
}
.quiz-item:last-child { border-bottom: none; margin-bottom: 0; }
.res-list {
  font-family: system-ui, sans-serif;
  font-size: 8.6pt;
  padding-left: 16pt;
}
.res-list li { margin-bottom: 5pt; }
.badge {
  display: inline-block;
  font-size: 7.2pt;
  font-weight: 700;
  padding: 1px 5px;
  border-radius: 3px;
  background: #e6f3f5;
  color: #125864;
  margin-right: 4px;
}
"""

def build_chapter_html(ch: dict, base_url: str) -> str:
    quiz_blocks = []
    answer_key = []
    for i, q in enumerate(ch.get("quiz", []), 1):
        opts = "".join(
            f"<li><strong>{chr(65+j)}.</strong> {html.escape(opt)}</li>"
            for j, opt in enumerate(q["options"])
        )
        quiz_blocks.append(
            f'<div class="quiz-item">'
            f'<p><strong>Q{i}. {html.escape(q["q"])}</strong></p>'
            f'<ul style="list-style:none;padding-left:8pt;margin:4pt 0;">{opts}</ul>'
            f'</div>'
        )
        answer_key.append(
            f'<li><strong>Q{i} ({chr(65+q["answer"])}):</strong> {html.escape(q["explanation"])}</li>'
        )

    res_items = "".join(
        f'<li><span class="badge">{html.escape(r["provider"])} · {html.escape(r["type"])}</span> '
        f'<strong>{html.escape(r["title"])}</strong> — {html.escape(r["description"])} '
        f'<br/><span style="color:#166f7d;font-size:7.8pt;">{html.escape(r["url"])}</span></li>'
        for r in ch.get("resources", [])
    )

    body_html = ch["html"].replace('src="assets/', f'src="{base_url}/assets/')

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<base href="{base_url}/" />
<style>{PDF_CSS}</style>
</head>
<body>
  <div class="pdf-cover-band">
    <div class="pdf-brand-row">
      <div class="pdf-author-chip">
        <img src="{base_url}/brand/satya-gunampalli.jpg" alt="Satya Gunampalli" />
        <div>
          <div style="font-weight:700;color:#ffffff;">Enterprise Agentic AI Architecture</div>
          <div style="color:#b8cade;">Satya Gunampalli · AI Transformation Leader</div>
        </div>
      </div>
      <img class="pdf-logo" src="{base_url}/brand/g5infotech-logo.png" alt="G5 InfoTech" />
    </div>
    <div class="pdf-part">{html.escape(ch.get("partLabel") or ch["label"])} · {html.escape(ch["label"])}</div>
    <div class="pdf-title">{html.escape(ch["title"])}</div>
    <p class="pdf-sub">{html.escape(ch.get("subtitle", ""))}</p>
  </div>

  {body_html}

  <div class="pdf-section-box" style="page-break-before: auto;">
    <h2 style="margin-top:0;border-top:none;padding-top:0;">Knowledge Check Questions</h2>
    {"".join(quiz_blocks)}
    <h3>Answer Key &amp; Architectural Rationales</h3>
    <ol style="font-size:8.6pt;font-family:system-ui,sans-serif;">{"".join(answer_key)}</ol>
  </div>

  <div class="pdf-section-box">
    <h2 style="margin-top:0;border-top:none;padding-top:0;">Deep-Dive Resources (AWS · Azure · GCP · Talks &amp; Blogs)</h2>
    <ul class="res-list">{res_items}</ul>
  </div>
</body>
</html>"""

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_server():
    handler = functools.partial(QuietHandler, directory=PUBLIC_DIR)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port

async def generate_all():
    os.makedirs(PDF_DIR, exist_ok=True)
    manifest = json.load(open(os.path.join(DATA_DIR, "manifest.json"), encoding="utf-8"))
    chapters = manifest["chapters"]

    httpd, port = start_server()
    base_url = f"http://127.0.0.1:{port}"

    header_tpl = (
        '<div style="width:100%;font-family:system-ui,sans-serif;font-size:7.5pt;color:#68788a;'
        'padding:0 0.7in;display:flex;justify-content:space-between;">'
        '<span>Enterprise Agentic AI Architecture · Satya Gunampalli</span>'
        '<span>satya-ai-guru.github.io/enterprise-agentic-ai-architecture</span>'
        '</div>'
    )
    footer_tpl = (
        '<div style="width:100%;font-family:system-ui,sans-serif;font-size:7.5pt;color:#68788a;'
        'padding:0 0.7in;display:flex;justify-content:space-between;">'
        '<span>© Satya Gunampalli · G5 InfoTech</span>'
        '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>'
        '</div>'
    )

    sem = asyncio.Semaphore(6)
    done_count = 0

    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)

        async def render_one(meta):
            nonlocal done_count
            slug = meta["slug"]
            out_pdf = os.path.join(PDF_DIR, f"{slug}.pdf")
            ch = json.load(open(os.path.join(CH_DIR, f"{slug}.json"), encoding="utf-8"))
            doc_html = build_chapter_html(ch, base_url)
            async with sem:
                page = await browser.new_page()
                await page.set_content(doc_html, wait_until="networkidle")
                await page.pdf(
                    path=out_pdf,
                    format="Letter",
                    print_background=True,
                    display_header_footer=True,
                    header_template=header_tpl,
                    footer_template=footer_tpl,
                    margin={"top": "0.72in", "bottom": "0.78in", "left": "0.68in", "right": "0.68in"},
                )
                await page.close()
                done_count += 1
                if done_count % 10 == 0 or done_count == len(chapters):
                    print(f"Generated {done_count}/{len(chapters)} PDFs...")

        await asyncio.gather(*(render_one(c) for c in chapters))
        await browser.close()

    httpd.shutdown()
    total_bytes = sum(os.path.getsize(os.path.join(PDF_DIR, f)) for f in os.listdir(PDF_DIR) if f.endswith(".pdf"))
    print(f"ALL {done_count} PDFs generated! Total size: {total_bytes / 1024 / 1024:.1f} MB")

if __name__ == "__main__":
    asyncio.run(generate_all())

#!/usr/bin/env python3
"""
High-Craft Bespoke Architectural Diagram Renderer (HTML/SVG -> Chrome -> Crisp WebP)
Renders all 9 complex diagrams that require layout-level arrow/header/text-fit fixes
at their exact original pixel dimensions so aspect ratios remain 100% identical across web & PDFs.
"""
import os
import io
from PIL import Image
from playwright.sync_api import sync_playwright

REPO_DIR = "/home/antigravity/satya-ai-guru/enterprise-agentic-ai-architecture"
FIG_DIR = os.path.join(REPO_DIR, "public/assets/figures")

COMMON_CSS = """
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%;
    height: 100%;
    background: #FFFFFF;
    font-family: 'Inter', 'DejaVu Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    -webkit-font-smoothing: antialiased;
    color: #0F2B4C;
    overflow: hidden;
  }
"""

SVG_DEFS = """
  <defs>
    <filter id="cardShadow" x="-4%" y="-6%" width="108%" height="118%">
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#0F223A" flood-opacity="0.09"/>
    </filter>
    <filter id="barShadow" x="-2%" y="-8%" width="104%" height="122%">
      <feDropShadow dx="0" dy="5" stdDeviation="6" flood-color="#0F223A" flood-opacity="0.14"/>
    </filter>
    <marker id="arrowEnd" viewBox="0 0 14 14" refX="11.5" refY="7" markerWidth="10.5" markerHeight="10.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 13 7 L 1 12.5 L 3.8 7 Z" fill="#1C4E72"/>
    </marker>
    <marker id="arrowStart" viewBox="0 0 14 14" refX="2.5" refY="7" markerWidth="10.5" markerHeight="10.5" orient="auto">
      <path d="M 13 1.5 L 1 7 L 13 12.5 L 10.2 7 Z" fill="#1C4E72"/>
    </marker>
  </defs>
"""

def wrap_svg(w: int, h: int, body: str, extra_css: str = "") -> str:
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>
{COMMON_CSS}
.canvas {{ width: {w}px; height: {h}px; background: #FFFFFF; }}
svg.diagram {{ width: {w}px; height: {h}px; display: block; }}
.box-title {{ font-size: 27px; font-weight: 700; fill: #133155; text-anchor: middle; }}
.box-sub {{ font-size: 21px; font-weight: 400; fill: #354C66; text-anchor: middle; }}
.banner-title {{ font-size: 27px; font-weight: 700; fill: #FFFFFF; text-anchor: middle; }}
.banner-sub {{ font-size: 21.5px; font-weight: 400; fill: #DCE7F5; text-anchor: middle; }}
.edge-label {{ font-size: 21px; font-weight: 500; fill: #2B4563; }}
.note-text {{ font-size: 22px; font-weight: 400; fill: #3D526A; text-anchor: middle; }}
{extra_css}
</style>
</head>
<body>
<div class="canvas">
<svg class="diagram" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
{SVG_DEFS}
{body}
</svg>
</div>
</body>
</html>"""


def html_blueprint_fig_01() -> str:
    """1570 x 1006 — Enterprise Agentic AI Logical Reference Architecture."""
    layers = [
        ("Experience", "Web  •  Mobile  •  Slack  •  Teams  •  APIs", "#E8F1FA", "#6A86A3"),
        ("Application", "Identity  •  Sessions  •  Conversation  •  Notifications", "#EBF3FA", "#6A86A3"),
        ("Agent orchestration", "Planner  •  Supervisor  •  Specialist agents  •  Workflow engine", "#EEEAF8", "#7D76A3"),
        ("Intelligence", "LLM gateway  •  Model router  •  Prompt registry  •  Existing LLMs", "#E5F3EC", "#648B78"),
        ("Context & knowledge", "Context assembly  •  RAG  •  Memory  •  Knowledge graph", "#FCF1DF", "#A48B62"),
        ("Integration & actions", "Tool registry  •  MCP  •  API gateway  •  Connectors", "#FCECE4", "#A47B68"),
        ("Enterprise systems & data", "Jira  •  GitHub  •  ServiceNow  •  CRM  •  ERP  •  Docs  •  Databases", "#E6F3E5", "#688C68"),
        ("State & platform", "Checkpoints  •  Queues  •  Scheduler  •  Runtime  •  Storage", "#ECEFF2", "#748290"),
    ]
    rows_html = []
    for i, (title, items, bg, border) in enumerate(layers):
        rows_html.append(f"""
        <div class="layer" style="background:{bg}; border-color:{border};">
          <div class="layer-title">{title}</div>
          <div class="layer-sep"></div>
          <div class="layer-items">{items}</div>
        </div>
        """)
        if i < len(layers) - 1:
            rows_html.append("""
            <div class="connector">
              <svg width="84" height="30" viewBox="0 0 84 30" fill="none">
                <line x1="28" y1="3" x2="28" y2="21" stroke="#1C4E72" stroke-width="2.6" stroke-linecap="round"/>
                <path d="M28 27 L22.5 18 L28 20.2 L33.5 18 Z" fill="#1C4E72"/>
                <line x1="56" y1="27" x2="56" y2="9" stroke="#1C4E72" stroke-width="2.6" stroke-linecap="round"/>
                <path d="M56 3 L50.5 12 L56 9.8 L61.5 12 Z" fill="#1C4E72"/>
              </svg>
            </div>
            """)

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>
{COMMON_CSS}
.canvas {{
  width: 1570px; height: 1006px; padding: 26px 76px;
  display: flex; flex-direction: column; justify-content: space-between; background: #FFFFFF;
}}
.header {{
  text-align: center; font-size: 31px; font-weight: 800; letter-spacing: 0.7px;
  color: #133155; margin-bottom: 6px;
}}
.stack {{ display: flex; flex-direction: column; align-items: center; width: 100%; }}
.layer {{
  width: 1260px; height: 67px; border-radius: 12px; border: 2px solid #6A86A3;
  box-shadow: 0 4px 12px rgba(15, 34, 58, 0.08); display: flex; align-items: center; padding: 0 36px;
}}
.layer-title {{ width: 390px; font-size: 23px; font-weight: 700; color: #133155; flex-shrink: 0; }}
.layer-sep {{ width: 1.5px; height: 30px; background: rgba(19, 49, 85, 0.16); margin-right: 32px; flex-shrink: 0; }}
.layer-items {{ font-size: 21px; font-weight: 500; color: #24384E; letter-spacing: 0.1px; }}
.connector {{ height: 30px; display: flex; align-items: center; justify-content: center; }}
.footer-bar {{
  width: 1418px; margin: 10px auto 0 auto; height: 70px;
  background: linear-gradient(180deg, #163760 0%, #112C4E 100%);
  border-radius: 10px; box-shadow: 0 6px 16px rgba(15, 34, 58, 0.14);
  display: flex; align-items: center; justify-content: center;
  color: #FFFFFF; font-size: 18.5px; font-weight: 700; letter-spacing: 0.5px; white-space: nowrap;
}}
</style>
</head>
<body>
  <div class="canvas">
    <div class="header">ENTERPRISE AGENTIC AI — LOGICAL REFERENCE ARCHITECTURE</div>
    <div class="stack">{"".join(rows_html)}</div>
    <div class="footer-bar">
      CROSS-CUTTING: SECURITY &nbsp;•&nbsp; GOVERNANCE &nbsp;•&nbsp; POLICY &nbsp;•&nbsp; AUDIT &nbsp;•&nbsp; OBSERVABILITY &nbsp;•&nbsp; EVALUATION &nbsp;•&nbsp; FINOPS
    </div>
  </div>
</body>
</html>"""


def html_ch01_fig_02() -> str:
    """1597 x 587 — Enterprise Agentic Control Loop.
    Fixes broken bottom-right double-arrow corner & cramped horizontal gaps."""
    body = """
    <!-- Row 1 (4 boxes, generous 48px horizontal gaps) -->
    <rect x="44" y="66" width="340" height="148" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="214" y="124" class="box-title">Objective</text>
    <text x="214" y="168" class="box-sub">Intent + constraints</text>

    <rect x="434" y="66" width="340" height="148" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="604" y="124" class="box-title">Agent runtime</text>
    <text x="604" y="168" class="box-sub">Context + plan</text>

    <rect x="824" y="66" width="340" height="148" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="994" y="124" class="box-title">Tool gateway</text>
    <text x="994" y="168" class="box-sub">Policy + validation</text>

    <rect x="1214" y="66" width="340" height="148" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1384" y="124" class="box-title">Enterprise</text>
    <text x="1384" y="168" class="box-sub">APIs + records</text>

    <!-- Row 2 (2 boxes) -->
    <rect x="44" y="316" width="340" height="148" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="214" y="374" class="box-title">Finish or escalate</text>
    <text x="214" y="418" class="box-sub">Evidence + review</text>

    <rect x="434" y="316" width="340" height="148" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="604" y="374" class="box-title">Verify outcome</text>
    <text x="604" y="418" class="box-sub">Observe + adapt</text>

    <!-- Footer caption -->
    <text x="798" y="534" class="note-text">Cross-cutting controls: identity, state, bounded execution, telemetry and evaluations</text>

    <!-- Crisp Orthogonal Arrows -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <line x1="388" y1="140" x2="426" y2="140" marker-end="url(#arrowEnd)"/>
      <line x1="778" y1="140" x2="816" y2="140" marker-end="url(#arrowEnd)"/>
      <line x1="1168" y1="140" x2="1206" y2="140" marker-end="url(#arrowEnd)"/>
      <!-- Continuous smooth rounded-elbow path from Enterprise down and left into Verify outcome -->
      <path d="M 1384 218 L 1384 374 Q 1384 390 1368 390 L 782 390" marker-end="url(#arrowEnd)"/>
      <!-- Verify outcome -> Agent runtime (upward adapt loop) -->
      <line x1="604" y1="312" x2="604" y2="222" marker-end="url(#arrowEnd)"/>
      <!-- Verify outcome -> Finish or escalate -->
      <line x1="430" y1="390" x2="392" y2="390" marker-end="url(#arrowEnd)"/>
    </g>
    """
    return wrap_svg(1597, 587, body)


def html_ch02_fig_02() -> str:
    """1669 x 753 — Seven-Step Governed Agent Execution Lifecycle.
    Fixes text overflow in 'Escalate or stop', cramped horizontal gaps, and raw stem poking into '6 Validate'."""
    body = """
    <!-- Row 1 -->
    <rect x="42" y="72" width="356" height="156" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="220" y="132" class="box-title">1  Receive</text>
    <text x="220" y="178" class="box-sub">Resolve task scope</text>

    <rect x="450" y="72" width="356" height="156" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="628" y="132" class="box-title">2  Assemble</text>
    <text x="628" y="178" class="box-sub">Authorized context</text>

    <rect x="858" y="72" width="356" height="156" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1036" y="132" class="box-title">3  Decide</text>
    <text x="1036" y="178" class="box-sub">Model proposes step</text>

    <rect x="1266" y="72" width="360" height="156" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1446" y="132" class="box-title">4  Authorize</text>
    <text x="1446" y="178" class="box-sub">Policy or approval</text>

    <!-- Row 2 -->
    <rect x="42" y="330" width="356" height="156" rx="12" fill="#FCF0DC" stroke="#B19063" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="220" y="390" class="box-title">Escalate or stop</text>
    <text x="220" y="436" class="box-sub" style="font-size:20px;">Blocked, uncertain, budget</text>

    <rect x="450" y="330" width="356" height="156" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="628" y="390" class="box-title">7  Complete</text>
    <text x="628" y="436" class="box-sub">Deliver evidence</text>

    <rect x="858" y="330" width="356" height="156" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1036" y="390" class="box-title">6  Validate</text>
    <text x="1036" y="436" class="box-sub">Check postconditions</text>

    <rect x="1266" y="330" width="360" height="156" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1446" y="390" class="box-title">5  Execute</text>
    <text x="1446" y="436" class="box-sub">Call tool; save result</text>

    <!-- Labels -->
    <text x="1058" y="287" class="edge-label">Iterate</text>
    <text x="628" y="556" class="edge-label" text-anchor="middle">If unable to continue safely</text>

    <!-- Footnote -->
    <text x="834" y="676" class="note-text" style="font-size:23px;">Persist state and telemetry at every transition; enforce budgets independently of the model.</text>

    <!-- Crisp Orthogonal Arrows -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <line x1="402" y1="150" x2="442" y2="150" marker-end="url(#arrowEnd)"/>
      <line x1="810" y1="150" x2="850" y2="150" marker-end="url(#arrowEnd)"/>
      <line x1="1218" y1="150" x2="1258" y2="150" marker-end="url(#arrowEnd)"/>
      <line x1="1446" y1="232" x2="1446" y2="322" marker-end="url(#arrowEnd)"/>
      <line x1="1262" y1="408" x2="1222" y2="408" marker-end="url(#arrowEnd)"/>
      <line x1="854" y1="408" x2="814" y2="408" marker-end="url(#arrowEnd)"/>
      <!-- Iterate loop 6 Validate -> 3 Decide -->
      <line x1="1036" y1="326" x2="1036" y2="236" marker-end="url(#arrowEnd)"/>
      <!-- Clean rounded-elbow fallback path 6 Validate -> Escalate or stop -->
      <path d="M 1036 490 L 1036 564 Q 1036 580 1020 580 L 236 580 Q 220 580 220 564 L 220 494" marker-end="url(#arrowEnd)"/>
    </g>
    """
    return wrap_svg(1669, 753, body)


def html_ch03_fig_02() -> str:
    """1800 x 835 — Durable Parallel Branch Workflow & Synthesis.
    Fixes the crooked diagonal arrow escaping the bottom-right corner of 'Durable workflow'
    by routing an ultra-clean orthogonal top fan-out branch to 'Reliability branch'."""
    body = """
    <!-- Row 1 -->
    <rect x="42" y="96" width="388" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="236" y="148" class="box-title">Trigger</text>
    <text x="236" y="190" class="box-sub">Event / schedule / user</text>

    <rect x="502" y="96" width="396" height="132" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="700" y="148" class="box-title">Durable workflow</text>
    <text x="700" y="190" class="box-sub">Deduplicate; scope</text>

    <rect x="974" y="96" width="366" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1157" y="148" class="box-title">Milestone branch</text>
    <text x="1157" y="190" class="box-sub">Read work records</text>

    <rect x="1392" y="96" width="366" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1575" y="148" class="box-title">Reliability branch</text>
    <text x="1575" y="190" class="box-sub">Read incident data</text>

    <!-- Row 2 -->
    <rect x="42" y="314" width="388" height="132" rx="12" fill="#FCF0DC" stroke="#B19063" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="236" y="366" class="box-title">Human approval</text>
    <text x="236" y="408" class="box-sub">Only if publishing</text>

    <rect x="502" y="314" width="396" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="700" y="366" class="box-title">Review gate</text>
    <text x="700" y="408" class="box-sub">Validate; bounded retry</text>

    <rect x="974" y="314" width="784" height="132" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1366" y="366" class="box-title">Risk synthesis agent</text>
    <text x="1366" y="408" class="box-sub">Resolve discrepancies; evidence IDs</text>

    <!-- Row 3 -->
    <rect x="42" y="532" width="388" height="128" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="236" y="582" class="box-title">Publish / retain</text>
    <text x="236" y="622" class="box-sub">Verify destination</text>

    <rect x="502" y="532" width="1256" height="128" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1130" y="582" class="box-title">Execution ledger and evidence store</text>
    <text x="1130" y="622" class="box-sub">Task / branch states, approvals, citations, receipts, budgets</text>

    <!-- Bottom Navy Bar -->
    <rect x="42" y="704" width="1716" height="86" rx="10" fill="#14325B" filter="url(#barShadow)"/>
    <text x="900" y="756" class="banner-title" style="font-size:25px;">Identity and policy &nbsp;&nbsp;•&nbsp;&nbsp; Tool gateway &nbsp;&nbsp;•&nbsp;&nbsp; Model gateway &nbsp;&nbsp;•&nbsp;&nbsp; Evaluation and telemetry</text>

    <!-- Crisp Orthogonal Arrows -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <!-- Trigger -> Durable workflow -->
      <line x1="434" y1="162" x2="494" y2="162" marker-end="url(#arrowEnd)"/>
      <!-- Durable workflow -> Milestone branch (direct) -->
      <line x1="902" y1="162" x2="966" y2="162" marker-end="url(#arrowEnd)"/>
      <!-- Durable workflow -> Reliability branch (crisp orthogonal overhead arc cleanly from top center!) -->
      <path d="M 700 92 L 700 46 Q 700 32 714 32 L 1561 32 Q 1575 32 1575 46 L 1575 88" marker-end="url(#arrowEnd)"/>
      <!-- Milestone branch & Reliability branch -> Risk synthesis agent -->
      <line x1="1157" y1="232" x2="1157" y2="306" marker-end="url(#arrowEnd)"/>
      <line x1="1575" y1="232" x2="1575" y2="306" marker-end="url(#arrowEnd)"/>
      <!-- Risk synthesis agent -> Review gate -> Human approval -> Publish / retain -->
      <line x1="970" y1="380" x2="906" y2="380" marker-end="url(#arrowEnd)"/>
      <line x1="498" y1="380" x2="438" y2="380" marker-end="url(#arrowEnd)"/>
      <line x1="236" y1="450" x2="236" y2="524" marker-end="url(#arrowEnd)"/>
    </g>
    <!-- Dashed audit/ledger persistence connectors -->
    <g fill="none" stroke="#4D6E8E" stroke-width="2.8" stroke-dasharray="9 7" stroke-linecap="round">
      <line x1="700" y1="450" x2="700" y2="528"/>
      <line x1="1366" y1="450" x2="1366" y2="528"/>
    </g>
    """
    return wrap_svg(1800, 835, body)


def html_ch04_fig_02() -> str:
    """1800 x 716 — Model Routing, Validation & Bounded Fallback Loop.
    Fixes the crooked diagonal top segment on the dashed 'Re-evaluate eligibility' feedback loop."""
    body = """
    <!-- Row 1 -->
    <rect x="42" y="72" width="380" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="232" y="124" class="box-title">Task requirements</text>
    <text x="232" y="166" class="box-sub">Risk, modality, schema</text>

    <rect x="486" y="72" width="380" height="132" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="676" y="124" class="box-title">Eligibility filter</text>
    <text x="676" y="166" class="box-sub">Policy and capabilities</text>

    <rect x="930" y="72" width="380" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1120" y="124" class="box-title">Select candidate</text>
    <text x="1120" y="166" class="box-sub">Quality, cost, SLO</text>

    <rect x="1374" y="72" width="384" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1566" y="124" class="box-title">Invoke model</text>
    <text x="1566" y="166" class="box-sub">Deadline and budget</text>

    <!-- Row 2 -->
    <rect x="930" y="310" width="380" height="132" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1120" y="362" class="box-title">Accept</text>
    <text x="1120" y="404" class="box-sub">Return typed result</text>

    <rect x="1374" y="310" width="384" height="132" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1566" y="362" class="box-title">Validate result</text>
    <text x="1566" y="404" class="box-sub">Schema, evidence, refusal</text>

    <!-- Row 3 -->
    <rect x="486" y="514" width="760" height="130" rx="12" fill="#FCF0DC" stroke="#B19063" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="866" y="566" class="box-title">Bounded alternative or escalation</text>
    <text x="866" y="608" class="box-sub">Only approved, compatible route</text>

    <!-- Labels -->
    <text x="1282" y="556" class="edge-label">If eligible failure</text>
    <text x="272" y="388" class="edge-label">Re-evaluate</text>
    <text x="272" y="416" class="edge-label">eligibility</text>

    <!-- Crisp Orthogonal Solid Arrows -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <line x1="426" y1="138" x2="478" y2="138" marker-end="url(#arrowEnd)"/>
      <line x1="870" y1="138" x2="922" y2="138" marker-end="url(#arrowEnd)"/>
      <line x1="1314" y1="138" x2="1366" y2="138" marker-end="url(#arrowEnd)"/>
      <line x1="1566" y1="208" x2="1566" y2="302" marker-end="url(#arrowEnd)"/>
      <line x1="1370" y1="376" x2="1318" y2="376" marker-end="url(#arrowEnd)"/>
      <!-- Validate result -> Bounded alternative or escalation (smooth rounded 90-deg bend) -->
      <path d="M 1566 446 L 1566 563 Q 1566 579 1550 579 L 1254 579" marker-end="url(#arrowEnd)"/>
    </g>

    <!-- Clean 100% Orthogonal Dashed Feedback Loop -> Eligibility filter bottom center! -->
    <path d="M 482 579 L 250 579 Q 234 579 234 563 L 234 300 Q 234 284 250 284 L 660 284 Q 676 284 676 268 L 676 212"
          fill="none" stroke="#1C4E72" stroke-width="3.0" stroke-dasharray="10 7" stroke-linecap="round" stroke-linejoin="round"
          marker-end="url(#arrowEnd)"/>
    """
    return wrap_svg(1800, 716, body)


def html_ch05_fig_02() -> str:
    """1800 x 914 — Governed 7-Step Execution Loop with Execution Ledger.
    Fixes zero-shaft tiny triangles and raw poked-in stem on '6 Verify'."""
    body = """
    <!-- Row 1 -->
    <rect x="42" y="84" width="388" height="142" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="236" y="140" class="box-title">1  Accept</text>
    <text x="236" y="182" class="box-sub">Identity, objective</text>

    <rect x="484" y="84" width="388" height="142" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="678" y="140" class="box-title">2  Retrieve</text>
    <text x="678" y="182" class="box-sub">Authorized evidence</text>

    <rect x="926" y="84" width="388" height="142" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1120" y="140" class="box-title">3  Decide</text>
    <text x="1120" y="182" class="box-sub">LLM proposes step</text>

    <rect x="1368" y="84" width="390" height="142" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1563" y="140" class="box-title">4  Authorize</text>
    <text x="1563" y="182" class="box-sub">Tool policy / approval</text>

    <!-- Row 2 -->
    <rect x="42" y="346" width="388" height="142" rx="12" fill="#FCF0DC" stroke="#B19063" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="236" y="402" class="box-title">Pause / stop</text>
    <text x="236" y="444" class="box-sub">Clarify, approve, fail</text>

    <rect x="484" y="346" width="388" height="142" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="678" y="402" class="box-title">7  Deliver</text>
    <text x="678" y="444" class="box-sub">Outcome + evidence</text>

    <rect x="926" y="346" width="388" height="142" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1120" y="402" class="box-title">6  Verify</text>
    <text x="1120" y="444" class="box-sub">Evidence, action result</text>

    <rect x="1368" y="346" width="390" height="142" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1563" y="402" class="box-title">5  Execute</text>
    <text x="1563" y="444" class="box-sub">Tool + receipt</text>

    <!-- Labels -->
    <text x="1142" y="294" class="edge-label">Replan</text>
    <text x="678" y="562" class="edge-label" text-anchor="middle">If blocked or budget exhausted</text>

    <!-- Navy Ledger Bar -->
    <rect x="42" y="644" width="1716" height="126" rx="10" fill="#14325B" filter="url(#barShadow)"/>
    <text x="900" y="694" class="banner-title">Execution ledger and trace</text>
    <text x="900" y="738" class="banner-sub">Correlate objective, evidence, model attempts, policy decisions, tool receipts and verification</text>

    <!-- Footnote -->
    <text x="900" y="846" class="note-text" style="font-size:23px;">No tool execution occurs before authorization; every transition is recorded.</text>

    <!-- Crisp Orthogonal Arrows -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <line x1="434" y1="155" x2="476" y2="155" marker-end="url(#arrowEnd)"/>
      <line x1="876" y1="155" x2="918" y2="155" marker-end="url(#arrowEnd)"/>
      <line x1="1318" y1="155" x2="1360" y2="155" marker-end="url(#arrowEnd)"/>
      <line x1="1563" y1="230" x2="1563" y2="338" marker-end="url(#arrowEnd)"/>
      <line x1="1364" y1="417" x2="1322" y2="417" marker-end="url(#arrowEnd)"/>
      <line x1="922" y1="417" x2="880" y2="417" marker-end="url(#arrowEnd)"/>
      <!-- Replan 6 Verify -> 3 Decide -->
      <line x1="1120" y1="342" x2="1120" y2="234" marker-end="url(#arrowEnd)"/>
      <!-- Fallback 6 Verify -> Pause / stop -->
      <path d="M 1120 492 L 1120 570 Q 1120 586 1104 586 L 252 586 Q 236 586 236 570 L 236 496" marker-end="url(#arrowEnd)"/>
    </g>
    """
    return wrap_svg(1800, 914, body)


def html_ch05_fig_03() -> str:
    """1800 x 1375 — AWS Workload Account & Agentic Execution Architecture."""
    body = """
    <!-- TOP BOX: Employee channels / trusted event sources -->
    <rect x="64" y="42" width="1280" height="86" rx="12" fill="#E9F2FA" stroke="#6E8BA7" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="704" y="94" class="box-title" style="font-size:28px;">Employee channels / trusted event sources</text>

    <!-- OUTER ZONE: AWS workload account / approved Region (centered pill cleanly inside arrow corridor!) -->
    <rect x="34" y="182" width="1340" height="944" rx="14" fill="#FAFBFD" stroke="#5E7B99" stroke-width="2.6" stroke-dasharray="11 7"/>
    <rect x="434" y="162" width="540" height="40" rx="20" fill="#E8F0F8" stroke="#5E7B99" stroke-width="1.8"/>
    <text x="704" y="189" style="font-size:20px; font-weight:700; fill:#133155;" text-anchor="middle">AWS workload account / approved Region</text>

    <!-- ROW 1 INSIDE AWS ACCOUNT -->
    <rect x="74" y="232" width="596" height="114" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="372" y="279" class="box-title">API Gateway / WAF</text>
    <text x="372" y="317" class="box-sub">Federated enterprise identity</text>

    <rect x="720" y="232" width="610" height="114" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1025" y="279" class="box-title">EventBridge / Scheduler</text>
    <text x="1025" y="317" class="box-sub">Validated trigger, scoped task</text>

    <!-- INNER ZONE: Private application execution / approved service endpoints -->
    <rect x="64" y="408" width="1280" height="584" rx="12" fill="#FFFFFF" stroke="#9EB4C8" stroke-width="2"/>
    <rect x="414" y="390" width="580" height="36" rx="18" fill="#F1F6FA" stroke="#9EB4C8" stroke-width="1.6"/>
    <text x="704" y="414" style="font-size:17px; font-weight:700; fill:#2B4563;" text-anchor="middle">Private application execution / approved service endpoints</text>

    <!-- ROW 2 INSIDE INNER ZONE -->
    <rect x="88" y="456" width="568" height="114" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="372" y="503" class="box-title">App + agent harness</text>
    <text x="372" y="541" class="box-sub">ECS/Fargate or AgentCore Runtime</text>

    <rect x="738" y="456" width="576" height="114" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1026" y="503" class="box-title">Durable workflow</text>
    <text x="1026" y="541" class="box-sub">Step Functions, SQS, task ledger</text>

    <!-- ROW 3 INSIDE INNER ZONE -->
    <rect x="88" y="654" width="382" height="112" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="279" y="700" class="box-title">Model gateway</text>
    <text x="279" y="737" class="box-sub">Bedrock adapter</text>

    <rect x="510" y="654" width="382" height="112" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="701" y="700" class="box-title">Context service</text>
    <text x="701" y="737" class="box-sub">Authorized retrieval</text>

    <rect x="932" y="654" width="382" height="112" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1123" y="700" class="box-title">Tool gateway</text>
    <text x="1123" y="737" class="box-sub">MCP/API + policy</text>

    <!-- ROW 4 INSIDE INNER ZONE -->
    <rect x="88" y="844" width="382" height="114" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="279" y="891" class="box-title">Amazon Bedrock</text>
    <text x="279" y="929" class="box-sub">Approved inference</text>

    <rect x="510" y="844" width="382" height="114" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="701" y="891" class="box-title">S3 / search index</text>
    <text x="701" y="929" class="box-sub">Knowledge + metadata</text>

    <rect x="932" y="844" width="382" height="114" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1123" y="891" class="box-title">DynamoDB / S3</text>
    <text x="1123" y="929" class="box-sub">State, evidence, receipts</text>

    <!-- NAVY BAR INSIDE AWS ACCOUNT -->
    <rect x="64" y="1016" width="1280" height="86" rx="10" fill="#14325B" filter="url(#barShadow)"/>
    <text x="704" y="1068" class="banner-title">Identity, IAM, policy, KMS and secrets</text>

    <!-- EXTERNAL RIGHT COLUMN -->
    <rect x="1442" y="456" width="322" height="162" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1603" y="516" class="box-title">Enterprise SaaS</text>
    <text x="1603" y="568" class="box-sub">Jira, Git, ServiceNow</text>

    <rect x="1442" y="672" width="322" height="162" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1603" y="732" class="box-title">Internal systems</text>
    <text x="1603" y="784" class="box-sub">APIs, DBs, telemetry</text>

    <text x="1603" y="894" class="note-text">Approved private links</text>
    <text x="1603" y="924" class="note-text">or controlled egress</text>

    <!-- BOTTOM FULL-WIDTH NAVY BAR -->
    <rect x="34" y="1146" width="1730" height="122" rx="10" fill="#14325B" filter="url(#barShadow)"/>
    <text x="899" y="1194" class="banner-title">Central operations / security account</text>
    <text x="899" y="1238" class="banner-sub">OpenTelemetry collector, CloudWatch or enterprise backend; audit and eval pipeline</text>

    <text x="900" y="1324" class="note-text" style="font-size:21.5px;">Logical placement: managed services are accessed via approved endpoints; not all reside in the VPC.</text>

    <!-- CRISP ORTHOGONAL ARCHITECTURAL ARROWS -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <line x1="372" y1="132" x2="372" y2="225" marker-end="url(#arrowEnd)"/>
      <line x1="1025" y1="132" x2="1025" y2="225" marker-end="url(#arrowEnd)"/>
      <line x1="372" y1="350" x2="372" y2="449" marker-end="url(#arrowEnd)"/>
      <line x1="1025" y1="350" x2="1025" y2="449" marker-end="url(#arrowEnd)"/>
      <line x1="664" y1="513" x2="730" y2="513" marker-start="url(#arrowStart)" marker-end="url(#arrowEnd)"/>

      <!-- Orthogonal fan-out bus from App + agent harness -> Model gateway, Context service, Tool gateway -->
      <line x1="372" y1="574" x2="372" y2="612"/>
      <circle cx="372" cy="612" r="4.5" fill="#1C4E72" stroke="none"/>
      <path d="M 372 612 L 291 612 Q 279 612 279 624 L 279 647" marker-end="url(#arrowEnd)"/>
      <path d="M 372 612 L 689 612 Q 701 612 701 624 L 701 647" marker-end="url(#arrowEnd)"/>
      <path d="M 689 612 L 1054 612 Q 1066 612 1066 624 L 1066 647" marker-end="url(#arrowEnd)"/>
      <circle cx="701" cy="612" r="4.5" fill="#1C4E72" stroke="none"/>

      <!-- Durable workflow -> Tool gateway (separate non-colliding port at x=1162) -->
      <line x1="1162" y1="574" x2="1162" y2="647" marker-end="url(#arrowEnd)"/>

      <!-- Row 3 <-> Row 4 -->
      <line x1="279" y1="774" x2="279" y2="836" marker-start="url(#arrowStart)" marker-end="url(#arrowEnd)"/>
      <line x1="701" y1="774" x2="701" y2="836" marker-start="url(#arrowStart)" marker-end="url(#arrowEnd)"/>
      <line x1="1123" y1="770" x2="1123" y2="837" marker-end="url(#arrowEnd)"/>

      <!-- Tool gateway <-> Enterprise SaaS & Internal systems -->
      <path d="M 1322 688 L 1394 688 Q 1406 688 1406 676 L 1406 549 Q 1406 537 1418 537 L 1434 537" marker-start="url(#arrowStart)" marker-end="url(#arrowEnd)"/>
      <path d="M 1322 732 L 1394 732 Q 1406 732 1406 742 Q 1406 753 1418 753 L 1434 753" marker-start="url(#arrowStart)" marker-end="url(#arrowEnd)"/>
    </g>
    """
    return wrap_svg(1800, 1375, body)


def html_ch06_fig_03() -> str:
    """1800 x 835 — Governed Tool Dispatch & Post-Write Reconciliation.
    Fixes raw stem poking into 'Gateway policy', sharp bend, and adds crisp shadows."""
    body = """
    <!-- Row 1 -->
    <rect x="42" y="66" width="382" height="134" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="233" y="120" class="box-title">Tool proposal</text>
    <text x="233" y="162" class="box-sub">Typed arguments</text>

    <rect x="486" y="66" width="382" height="134" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="677" y="120" class="box-title">Gateway policy</text>
    <text x="677" y="162" class="box-sub">Resource + action check</text>

    <rect x="930" y="66" width="382" height="134" rx="12" fill="#FCF0DC" stroke="#B19063" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1121" y="120" class="box-title">Approval if required</text>
    <text x="1121" y="162" class="box-sub">Bind payload + expiry</text>

    <rect x="1374" y="66" width="384" height="134" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1566" y="120" class="box-title">Dispatch</text>
    <text x="1566" y="162" class="box-sub">Scoped connector identity</text>

    <!-- Row 2 -->
    <rect x="42" y="340" width="382" height="134" rx="12" fill="#FCF0DC" stroke="#B19063" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="233" y="394" class="box-title">Block or escalate</text>
    <text x="233" y="436" class="box-sub">Denied / expired</text>

    <rect x="486" y="340" width="382" height="134" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="677" y="394" class="box-title">Result contract</text>
    <text x="677" y="436" class="box-sub">Verified / unknown</text>

    <rect x="930" y="340" width="382" height="134" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1121" y="394" class="box-title">Reconcile / verify</text>
    <text x="1121" y="436" class="box-sub">Read target, compare</text>

    <rect x="1374" y="340" width="384" height="134" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1566" y="394" class="box-title">Enterprise API</text>
    <text x="1566" y="436" class="box-sub">Write and receipt</text>

    <!-- Inline labels -->
    <text x="454" y="254" class="edge-label" text-anchor="middle">Policy failure</text>
    <text x="1121" y="556" class="note-text" style="font-size:23px;">Timeout after dispatch? Reconcile before retry.</text>

    <!-- Navy Bar -->
    <rect x="42" y="640" width="1716" height="126" rx="10" fill="#14325B" filter="url(#barShadow)"/>
    <text x="900" y="690" class="banner-title">Durable action ledger</text>
    <text x="900" y="734" class="banner-sub">Operation ID, frozen request, approval, attempt, provider receipt, verification and audit</text>

    <!-- Crisp Orthogonal Arrows -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <line x1="428" y1="133" x2="478" y2="133" marker-end="url(#arrowEnd)"/>
      <line x1="872" y1="133" x2="922" y2="133" marker-end="url(#arrowEnd)"/>
      <line x1="1316" y1="133" x2="1366" y2="133" marker-end="url(#arrowEnd)"/>
      <line x1="1566" y1="204" x2="1566" y2="332" marker-end="url(#arrowEnd)"/>
      <line x1="1370" y1="407" x2="1320" y2="407" marker-end="url(#arrowEnd)"/>
      <line x1="926" y1="407" x2="876" y2="407" marker-end="url(#arrowEnd)"/>
      <!-- Smooth rounded-elbow policy failure path from Gateway policy -> Block or escalate -->
      <path d="M 677 204 L 677 256 Q 677 272 661 272 L 249 272 Q 233 272 233 288 L 233 332" marker-end="url(#arrowEnd)"/>
    </g>
    """
    return wrap_svg(1800, 835, body)


def html_ch08_fig_01() -> str:
    """1800 x 919 — Enterprise Data Integration & Context Architecture.
    Fixes ALL colliding V-arrows, diagonal fan-outs, crushed <->, and awkward bottom-left diagonal jump."""
    body = """
    <!-- Row 1: 4 Data Source Boxes -->
    <rect x="42" y="54" width="396" height="128" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="240" y="106" class="box-title">Documents / messages</text>
    <text x="240" y="148" class="box-sub">Confluence, Drive, Slack</text>

    <rect x="476" y="54" width="396" height="128" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="674" y="106" class="box-title">Work and code</text>
    <text x="674" y="148" class="box-sub">Jira, GitHub, ServiceNow</text>

    <rect x="928" y="54" width="396" height="128" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1126" y="106" class="box-title">Operational signals</text>
    <text x="1126" y="148" class="box-sub">Logs, metrics, traces</text>

    <rect x="1362" y="54" width="396" height="128" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1560" y="106" class="box-title">Structured records</text>
    <text x="1560" y="148" class="box-sub">Databases, CRM, ERP</text>

    <!-- Row 2: Ingestion & Federated Live Queries -->
    <rect x="42" y="264" width="830" height="134" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="457" y="318" class="box-title">Ingestion and indexing</text>
    <text x="457" y="362" class="box-sub">Batch / CDC / events  →  parse, classify, chunk, embed</text>

    <rect x="928" y="264" width="830" height="134" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1343" y="318" class="box-title">Federated live queries</text>
    <text x="1343" y="362" class="box-sub">Scoped API, SQL, telemetry and search adapters</text>

    <!-- Row 3: Search indexes | Graph / catalog | Context service -->
    <rect x="42" y="476" width="386" height="122" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="235" y="526" class="box-title">Search indexes</text>
    <text x="235" y="566" class="box-sub">Vector + keyword</text>

    <rect x="466" y="476" width="386" height="122" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="659" y="526" class="box-title">Graph / catalog</text>
    <text x="659" y="566" class="box-sub">Entities, lineage, ACLs</text>

    <rect x="928" y="476" width="830" height="122" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1343" y="526" class="box-title">Context service</text>
    <text x="1343" y="566" class="box-sub">Retrieve, authorize, rank, verify + pack</text>

    <!-- Row 4: Agent invocation -->
    <rect x="928" y="652" width="830" height="92" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1343" y="692" class="box-title" style="font-size:26px;">Agent invocation</text>
    <text x="1343" y="726" class="box-sub" style="font-size:20px;">Scoped evidence + approved tool definitions</text>

    <!-- Bottom Navy Bar -->
    <rect x="42" y="772" width="1716" height="114" rx="10" fill="#14325B" filter="url(#barShadow)"/>
    <text x="900" y="818" class="banner-title">Governance across ingestion and retrieval</text>
    <text x="900" y="858" class="banner-sub">Identity, classification, source versions, retention, revocation, encryption and evaluation</text>

    <!-- Crisp Orthogonal Architectural Buses -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <!-- Left fan-in: Documents / messages + Work and code -> Ingestion and indexing -->
      <path d="M 240 186 L 240 212 Q 240 224 252 224 L 457 224"/>
      <path d="M 674 186 L 674 212 Q 674 224 662 224 L 457 224"/>
      <circle cx="457" cy="224" r="4.5" fill="#1C4E72" stroke="none"/>
      <line x1="457" y1="224" x2="457" y2="257" marker-end="url(#arrowEnd)"/>

      <!-- Right fan-in: Operational signals + Structured records -> Federated live queries -->
      <path d="M 1126 186 L 1126 212 Q 1126 224 1138 224 L 1343 224"/>
      <path d="M 1560 186 L 1560 212 Q 1560 224 1548 224 L 1343 224"/>
      <circle cx="1343" cy="224" r="4.5" fill="#1C4E72" stroke="none"/>
      <line x1="1343" y1="224" x2="1343" y2="257" marker-end="url(#arrowEnd)"/>

      <!-- Left fan-out: Ingestion and indexing -> Search indexes & Graph / catalog -->
      <line x1="457" y1="402" x2="457" y2="436"/>
      <circle cx="457" cy="436" r="4.5" fill="#1C4E72" stroke="none"/>
      <path d="M 457 436 L 247 436 Q 235 436 235 448 L 235 469" marker-end="url(#arrowEnd)"/>
      <path d="M 457 436 L 647 436 Q 659 436 659 448 L 659 469" marker-end="url(#arrowEnd)"/>

      <!-- Federated live queries <-> Context service -->
      <line x1="1343" y1="406" x2="1343" y2="468" marker-start="url(#arrowStart)" marker-end="url(#arrowEnd)"/>

      <!-- Graph / catalog <-> Context service (generous 76px clean horizontal bidirectional!) -->
      <line x1="860" y1="520" x2="920" y2="520" marker-start="url(#arrowStart)" marker-end="url(#arrowEnd)"/>

      <!-- Search indexes -> Context service (clean 100% orthogonal bus under Graph / catalog into lower-left side of Context service!) -->
      <path d="M 235 602 L 235 636 Q 235 650 249 650 L 876 650 Q 890 650 890 636 L 890 584 Q 890 572 902 572 L 920 572" marker-end="url(#arrowEnd)"/>

      <!-- Context service -> Agent invocation -->
      <line x1="1343" y1="602" x2="1343" y2="645" marker-end="url(#arrowEnd)"/>
    </g>
    """
    return wrap_svg(1800, 919, body)


def html_ch25_fig_01() -> str:
    """1800 x 839 — Telemetry Architecture & Governed Analytics.
    Fixes the original diagonal arrow that sliced straight through the middle of 'Collection and governance'
    by providing a clean dedicated vertical conduit from 'Enterprise agent application' to 'Governed business analytics'."""
    body = """
    <!-- Row 0: Full-width Enterprise agent application -->
    <rect x="42" y="32" width="1716" height="146" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="900" y="90" class="box-title">Enterprise agent application</text>
    <text x="900" y="138" class="box-sub">Runtime, model gateway, tools, context and evals</text>

    <!-- Row 1: 3 boxes slightly inset on right so a dedicated vertical bus connects Row 0 -> Row 2 with ZERO crossings -->
    <rect x="42" y="228" width="516" height="146" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="300" y="286" class="box-title">Instrumentation</text>
    <text x="300" y="334" class="box-sub">OTel SDKs and domain events</text>

    <rect x="604" y="228" width="516" height="146" rx="12" fill="#FCF0DC" stroke="#B19063" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="862" y="286" class="box-title">Collection and governance</text>
    <text x="862" y="334" class="box-sub">Normalize, redact, route, sample</text>

    <rect x="1166" y="228" width="512" height="146" rx="12" fill="#EBF3FA" stroke="#6E8BA7" stroke-width="2" filter="url(#cardShadow)"/>
    <text x="1422" y="286" class="box-title">Operational backends</text>
    <text x="1422" y="334" class="box-sub">Metrics, logs and traces</text>

    <!-- Row 2: 2 equal wide boxes -->
    <rect x="42" y="428" width="832" height="146" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="458" y="486" class="box-title">LLM diagnostics and evals</text>
    <text x="458" y="534" class="box-sub">Experiments, scores, annotations</text>

    <rect x="924" y="428" width="834" height="146" rx="12" fill="#E1F3EB" stroke="#608B78" stroke-width="2.2" filter="url(#cardShadow)"/>
    <text x="1341" y="486" class="box-title">Governed business analytics</text>
    <text x="1341" y="534" class="box-sub">Usage, outcomes and audit facts</text>

    <!-- Bottom Navy Footer Bar -->
    <rect x="42" y="684" width="1716" height="122" rx="10" fill="#14325B" filter="url(#barShadow)"/>
    <text x="900" y="736" class="banner-title" style="font-size:25px;">Own the telemetry contract, choose backends by purpose, and preserve authoritative</text>
    <text x="900" y="772" class="banner-title" style="font-size:25px;">evidence independently.</text>

    <!-- Crisp 100% Orthogonal Arrows (ZERO boxes sliced, ZERO crossings!) -->
    <g fill="none" stroke="#1C4E72" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
      <!-- Enterprise agent application -> Instrumentation -->
      <line x1="300" y1="182" x2="300" y2="220" marker-end="url(#arrowEnd)"/>
      <!-- Instrumentation -> Collection and governance -> Operational backends -->
      <line x1="562" y1="301" x2="596" y2="301" marker-end="url(#arrowEnd)"/>
      <line x1="1124" y1="301" x2="1158" y2="301" marker-end="url(#arrowEnd)"/>
      <!-- Collection and governance -> LLM diagnostics and evals (clean orthogonal bus) -->
      <path d="M 862 378 L 862 392 Q 862 402 850 402 L 470 402 Q 458 402 458 412 L 458 420" marker-end="url(#arrowEnd)"/>
      <!-- Enterprise agent application -> Governed business analytics (dedicated clean vertical right conduit!) -->
      <line x1="1718" y1="182" x2="1718" y2="420" marker-end="url(#arrowEnd)"/>
    </g>
    """
    return wrap_svg(1800, 839, body)


BESPOKE_RENDERERS = [
    ("00-book-blueprint-fig-01.webp", 1570, 1006, html_blueprint_fig_01),
    ("chapter-01-the-evolution-of-enterprise-applications-fig-02.webp", 1597, 587, html_ch01_fig_02),
    ("chapter-02-anatomy-of-an-enterprise-ai-agent-fig-02.webp", 1669, 753, html_ch02_fig_02),
    ("chapter-03-agentic-application-design-patterns-fig-02.webp", 1800, 835, html_ch03_fig_02),
    ("chapter-04-choosing-and-integrating-foundation-mode-fig-02.webp", 1800, 716, html_ch04_fig_02),
    ("chapter-05-the-enterprise-agentic-ai-reference-arch-fig-02.webp", 1800, 914, html_ch05_fig_02),
    ("chapter-05-the-enterprise-agentic-ai-reference-arch-fig-03.webp", 1800, 1375, html_ch05_fig_03),
    ("chapter-06-detailed-component-architecture-fig-03.webp", 1800, 835, html_ch06_fig_03),
    ("chapter-08-enterprise-data-integration-and-context--fig-01.webp", 1800, 919, html_ch08_fig_01),
    ("chapter-25-llm-observability-tools-and-technology-a-fig-01.webp", 1800, 839, html_ch25_fig_01),
]

def render_all():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for filename, w, h, fn in BESPOKE_RENDERERS:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.set_content(fn(), wait_until="load")
            png_bytes = page.screenshot(type="png", full_page=False)
            page.close()
            im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
            out_path = os.path.join(FIG_DIR, filename)
            im.save(out_path, "WEBP", quality=92, method=5)
            print(f"Rendered bespoke diagram: {filename} ({im.size[0]}x{im.size[1]})")
        browser.close()

if __name__ == "__main__":
    render_all()

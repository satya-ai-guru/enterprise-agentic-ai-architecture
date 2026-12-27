#!/usr/bin/env python3
"""
Author Chapter 39: Continuous Improvement and Learning Loops (Part X)
Faithfully built from Enterprise_Agentic_AI_Architecture_Book_Blueprint.docx
in the exact architectural voice, structure, and diagram style of the book.
"""
import html
import json
import os
import re

REPO_DIR = "/home/antigravity/satya-ai-guru/enterprise-agentic-ai-architecture"
FIG_DIR = os.path.join(REPO_DIR, "public/assets/figures")
DATA_DIR = os.path.join(REPO_DIR, "public/data/chapters")
SCRATCH_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/2f589c62-8a2c-4f5e-9212-497982dff948/scratch"

SLUG = "chapter-39-continuous-improvement-and-learning-lo"

FIG1_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 620" width="1200" height="620" role="img" aria-label="Figure 39.1 Enterprise Continuous Improvement and Learning Loop">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#17365D"/>
    </marker>
    <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1B7F8E"/>
    </marker>
    <filter id="sh" x="-4%" y="-4%" width="108%" height="112%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0F223A" flood-opacity="0.08"/>
    </filter>
  </defs>
  <rect width="1200" height="620" rx="12" fill="#FAF8F3"/>
  <rect x="24" y="20" width="1152" height="580" rx="10" fill="none" stroke="#D9D3C7" stroke-width="1.5"/>

  <!-- Header -->
  <text x="52" y="58" font-family="Georgia, serif" font-size="22" font-weight="700" fill="#17365D">Figure 39.1  The Governed Enterprise Continuous Improvement &amp; Learning Loop</text>
  <text x="52" y="82" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" fill="#4A5D73">Closed-loop evidence pipeline turning production telemetry and human review into versioned, regression-tested releases—never uncontrolled self-modification</text>

  <!-- Governance Control Plane Banner -->
  <rect x="52" y="104" width="1096" height="54" rx="8" fill="#17365D" filter="url(#sh)"/>
  <text x="600" y="128" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#FAF8F3" letter-spacing="0.8">CROSS-CUTTING GOVERNANCE, AUDIT &amp; CHANGE-CONTROL PLANE</text>
  <text x="600" y="147" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#C9DCEB">Immutable Versioning · Approval Workflows · PII Redaction in Datasets · Statistical Release Gates · Instant Rollback Authority</text>

  <!-- Top Row Stages (1 to 4) -->
  <!-- Stage 1 -->
  <rect x="52" y="194" width="242" height="148" rx="8" fill="#FFFFFF" stroke="#17365D" stroke-width="1.8" filter="url(#sh)"/>
  <rect x="52" y="194" width="242" height="32" rx="8" fill="#17365D"/>
  <text x="66" y="215" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">1. PRODUCTION TELEMETRY</text>
  <text x="66" y="248" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600" fill="#17365D">Live Evidence Capture</text>
  <text x="66" y="269" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Distributed OTel traces &amp; spans</text>
  <text x="66" y="287" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Tool receipts &amp; guardrail triggers</text>
  <text x="66" y="305" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Implicit &amp; explicit user feedback</text>
  <text x="66" y="323" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Verified business outcome tags</text>

  <!-- Stage 2 -->
  <rect x="336" y="194" width="242" height="148" rx="8" fill="#FFFFFF" stroke="#1B7F8E" stroke-width="1.8" filter="url(#sh)"/>
  <rect x="336" y="194" width="242" height="32" rx="8" fill="#1B7F8E"/>
  <text x="350" y="215" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">2. FAILURE ANALYSIS</text>
  <text x="350" y="248" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600" fill="#17365D">Root-Cause Taxonomy</text>
  <text x="350" y="269" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Cluster retrieval vs. tool vs. logic</text>
  <text x="350" y="287" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Identify silent hallucinations</text>
  <text x="350" y="305" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Rank by business impact &amp; freq.</text>
  <text x="350" y="323" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Domain SME error adjudication</text>

  <!-- Stage 3 -->
  <rect x="620" y="194" width="242" height="148" rx="8" fill="#FFFFFF" stroke="#1B7F8E" stroke-width="1.8" filter="url(#sh)"/>
  <rect x="620" y="194" width="242" height="32" rx="8" fill="#1B7F8E"/>
  <text x="634" y="215" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">3. EVAL DATASET CURATION</text>
  <text x="634" y="248" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600" fill="#17365D">Living Golden Benchmarks</text>
  <text x="634" y="269" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Convert failures into test cases</text>
  <text x="634" y="287" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Redact PII &amp; sensitive payloads</text>
  <text x="634" y="305" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Stratified slice coverage tags</text>
  <text x="634" y="323" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Versioned dataset snapshots</text>

  <!-- Stage 4 -->
  <rect x="904" y="194" width="244" height="148" rx="8" fill="#FFFFFF" stroke="#C08234" stroke-width="1.8" filter="url(#sh)"/>
  <rect x="904" y="194" width="244" height="32" rx="8" fill="#C08234"/>
  <text x="918" y="215" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">4. TARGETED ENGINEERING</text>
  <text x="918" y="248" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600" fill="#17365D">Controlled Artifact Changes</text>
  <text x="918" y="269" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Prompt &amp; policy refinements</text>
  <text x="918" y="287" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Chunking &amp; retrieval tuning</text>
  <text x="918" y="305" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Tool schema &amp; routing fixes</text>
  <text x="918" y="323" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Model upgrade or distillation</text>

  <!-- Arrows Top Row -->
  <line x1="294" y1="268" x2="332" y2="268" stroke="#17365D" stroke-width="2.2" marker-end="url(#arr)"/>
  <line x1="578" y1="268" x2="616" y2="268" stroke="#17365D" stroke-width="2.2" marker-end="url(#arr)"/>
  <line x1="862" y1="268" x2="900" y2="268" stroke="#17365D" stroke-width="2.2" marker-end="url(#arr)"/>

  <!-- Down Arrow Stage 4 -> Stage 5 -->
  <line x1="1026" y1="342" x2="1026" y2="404" stroke="#17365D" stroke-width="2.2" marker-end="url(#arr)"/>

  <!-- Bottom Row Stages (7 <- 6 <- 5) -->
  <!-- Stage 5 -->
  <rect x="820" y="408" width="328" height="156" rx="8" fill="#FFFFFF" stroke="#C08234" stroke-width="1.8" filter="url(#sh)"/>
  <rect x="820" y="408" width="328" height="32" rx="8" fill="#C08234"/>
  <text x="834" y="429" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">5. SIX-LEVEL REGRESSION &amp; SAFETY GATES</text>
  <text x="834" y="462" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600" fill="#17365D">Automated Pre-Release Verification</text>
  <text x="834" y="483" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Deterministic contract &amp; schema checks</text>
  <text x="834" y="501" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Calibrated LLM-as-a-Judge rubric suites</text>
  <text x="834" y="519" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Red-team prompt-injection &amp; policy suite</text>
  <text x="834" y="537" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Latency, token &amp; unit-cost budget gates</text>

  <!-- Stage 6 -->
  <rect x="436" y="408" width="328" height="156" rx="8" fill="#FFFFFF" stroke="#17365D" stroke-width="1.8" filter="url(#sh)"/>
  <rect x="436" y="408" width="328" height="32" rx="8" fill="#17365D"/>
  <text x="450" y="429" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">6. CONTROLLED EXPERIMENTATION &amp; ROLLOUT</text>
  <text x="450" y="462" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600" fill="#17365D">Progressive Risk-Bounded Exposure</text>
  <text x="450" y="483" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Dark-launch shadow traffic replay</text>
  <text x="450" y="501" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Cohort A/B &amp; canary traffic splitting (1%→100%)</text>
  <text x="450" y="519" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Statistical significance &amp; guardrail triggers</text>
  <text x="450" y="537" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Automated circuit-breaker rollback</text>

  <!-- Stage 7 -->
  <rect x="52" y="408" width="328" height="156" rx="8" fill="#FFFFFF" stroke="#1B7F8E" stroke-width="1.8" filter="url(#sh)"/>
  <rect x="52" y="408" width="328" height="32" rx="8" fill="#1B7F8E"/>
  <text x="66" y="429" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">7. PRODUCTION VALIDATION &amp; DRIFT WATCH</text>
  <text x="66" y="462" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600" fill="#17365D">Confirmed Business Impact</text>
  <text x="66" y="483" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Compare real KPIs vs. baseline cohort</text>
  <text x="66" y="501" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Monitor evaluator-to-human agreement drift</text>
  <text x="66" y="519" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Archive promotion evidence for audit</text>
  <text x="66" y="537" font-family="system-ui, sans-serif" font-size="11.5" fill="#3D4F63">• Feed new baseline back into Stage 1</text>

  <!-- Arrows Bottom Row (Right to Left) -->
  <line x1="820" y1="486" x2="768" y2="486" stroke="#17365D" stroke-width="2.2" marker-end="url(#arr)"/>
  <line x1="436" y1="486" x2="384" y2="486" stroke="#17365D" stroke-width="2.2" marker-end="url(#arr)"/>

  <!-- Feedback Loop Up Arrow Stage 7 -> Stage 1 -->
  <line x1="173" y1="408" x2="173" y2="346" stroke="#1B7F8E" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#arr-teal)"/>
  <rect x="94" y="362" width="158" height="24" rx="12" fill="#E6F4F6" stroke="#1B7F8E" stroke-width="1"/>
  <text x="173" y="378" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#14636F">CONTINUOUS CYCLE</text>
</svg>
"""

FIG2_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 540" width="1200" height="540" role="img" aria-label="Figure 39.2 Four Dimensions of Agentic Drift and Automated Containment">
  <defs>
    <marker id="a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#17365D"/>
    </marker>
  </defs>
  <rect width="1200" height="540" rx="12" fill="#FAF8F3"/>
  <rect x="24" y="20" width="1152" height="500" rx="10" fill="none" stroke="#D9D3C7" stroke-width="1.5"/>

  <text x="52" y="56" font-family="Georgia, serif" font-size="21" font-weight="700" fill="#17365D">Figure 39.2  The Four Dimensions of Agentic Drift &amp; Automated Containment</text>
  <text x="52" y="80" font-family="system-ui, sans-serif" font-size="13" fill="#4A5D73">Why static agent deployments degrade over time—and how continuous drift monitors trigger governed remediation workflows</text>

  <!-- 4 Drift Sources -->
  <g font-family="system-ui, sans-serif">
    <rect x="52" y="108" width="256" height="90" rx="8" fill="#FFFFFF" stroke="#17365D" stroke-width="1.6"/>
    <text x="68" y="132" font-size="12.5" font-weight="700" fill="#17365D">1. Model &amp; Provider Drift</text>
    <text x="68" y="152" font-size="11.5" fill="#44566A">Silent checkpoint updates, safety</text>
    <text x="68" y="169" font-size="11.5" fill="#44566A">tuning shifts, latency variance,</text>
    <text x="68" y="186" font-size="11.5" fill="#44566A">tool-calling syntax regressions</text>

    <rect x="52" y="210" width="256" height="90" rx="8" fill="#FFFFFF" stroke="#1B7F8E" stroke-width="1.6"/>
    <text x="68" y="234" font-size="12.5" font-weight="700" fill="#1B7F8E">2. Knowledge &amp; Corpus Drift</text>
    <text x="68" y="254" font-size="11.5" fill="#44566A">Stale policies, broken doc syncs,</text>
    <text x="68" y="271" font-size="11.5" fill="#44566A">embedding index staleness,</text>
    <text x="68" y="288" font-size="11.5" fill="#44566A">conflicting enterprise SOPs</text>

    <rect x="52" y="312" width="256" height="90" rx="8" fill="#FFFFFF" stroke="#C08234" stroke-width="1.6"/>
    <text x="68" y="336" font-size="12.5" font-weight="700" fill="#A0661E">3. Tool &amp; Environment Drift</text>
    <text x="68" y="356" font-size="11.5" fill="#44566A">Upstream API schema changes,</text>
    <text x="68" y="373" font-size="11.5" fill="#44566A">MCP server contract updates,</text>
    <text x="68" y="390" font-size="11.5" fill="#44566A">RBAC/entitlement migrations</text>

    <rect x="52" y="414" width="256" height="90" rx="8" fill="#FFFFFF" stroke="#7A3E48" stroke-width="1.6"/>
    <text x="68" y="438" font-size="12.5" font-weight="700" fill="#7A3E48">4. Evaluator &amp; Intent Drift</text>
    <text x="68" y="458" font-size="11.5" fill="#44566A">LLM-judge calibration decay,</text>
    <text x="68" y="475" font-size="11.5" fill="#44566A">new user task distributions,</text>
    <text x="68" y="492" font-size="11.5" fill="#44566A">Goodhart gaming of proxy KPIs</text>
  </g>

  <!-- Connectors to Detector -->
  <line x1="308" y1="153" x2="390" y2="275" stroke="#17365D" stroke-width="1.8" marker-end="url(#a2)"/>
  <line x1="308" y1="255" x2="390" y2="290" stroke="#1B7F8E" stroke-width="1.8" marker-end="url(#a2)"/>
  <line x1="308" y1="357" x2="390" y2="315" stroke="#C08234" stroke-width="1.8" marker-end="url(#a2)"/>
  <line x1="308" y1="459" x2="390" y2="335" stroke="#7A3E48" stroke-width="1.8" marker-end="url(#a2)"/>

  <!-- Central Detection Hub -->
  <rect x="396" y="198" width="320" height="214" rx="10" fill="#17365D"/>
  <text x="556" y="230" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">DRIFT &amp; ANOMALY DETECTION ENGINE</text>
  <rect x="418" y="246" width="276" height="44" rx="6" fill="#234A78"/>
  <text x="556" y="264" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#FAF8F3">Canary Probe Suite (Scheduled)</text>
  <text x="556" y="281" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#C9DCEB">Fixed golden prompts run hourly/daily</text>

  <rect x="418" y="300" width="276" height="44" rx="6" fill="#234A78"/>
  <text x="556" y="318" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#FAF8F3">Live Statistical Shift Monitors</text>
  <text x="556" y="335" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#C9DCEB">PSI on embeddings, tool error spikes, cost/task</text>

  <rect x="418" y="354" width="276" height="44" rx="6" fill="#234A78"/>
  <text x="556" y="372" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#FAF8F3">Judge-vs-Human Calibration Audit</text>
  <text x="556" y="389" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#C9DCEB">Weekly Cohen's κ &amp; stratified SME review</text>

  <!-- Connectors to Actions -->
  <line x1="716" y1="250" x2="796" y2="175" stroke="#17365D" stroke-width="2" marker-end="url(#a2)"/>
  <line x1="716" y1="305" x2="796" y2="305" stroke="#17365D" stroke-width="2" marker-end="url(#a2)"/>
  <line x1="716" y1="360" x2="796" y2="435" stroke="#17365D" stroke-width="2" marker-end="url(#a2)"/>

  <!-- Three Graduated Response Tiers -->
  <g font-family="system-ui, sans-serif">
    <rect x="802" y="114" width="346" height="112" rx="8" fill="#FFF8EC" stroke="#C08234" stroke-width="1.6"/>
    <text x="820" y="139" font-size="12.5" font-weight="700" fill="#8C5312">TIER 1 — ADVISORY &amp; QUEUEING</text>
    <text x="820" y="160" font-size="11.5" fill="#4A3A28">• Minor latency/token drift (&lt;10%)</text>
    <text x="820" y="178" font-size="11.5" fill="#4A3A28">• Auto-tag traces for next sprint eval curation</text>
    <text x="820" y="196" font-size="11.5" fill="#4A3A28">• Notify agent product owner &amp; platform SRE</text>

    <rect x="802" y="246" width="346" height="118" rx="8" fill="#EBF6F7" stroke="#1B7F8E" stroke-width="1.6"/>
    <text x="820" y="271" font-size="12.5" font-weight="700" fill="#125D68">TIER 2 — AUTONOMY THROTTLING</text>
    <text x="820" y="292" font-size="11.5" fill="#29484D">• Groundedness drop or tool-failure spike</text>
    <text x="820" y="310" font-size="11.5" fill="#29484D">• Automatically raise HITL approval threshold</text>
    <text x="820" y="328" font-size="11.5" fill="#29484D">• Route traffic to pinned fallback model</text>
    <text x="820" y="346" font-size="11.5" fill="#29484D">• Trigger shadow replay of golden benchmark</text>

    <rect x="802" y="384" width="346" height="114" rx="8" fill="#FDF1F2" stroke="#9B2C3B" stroke-width="1.6"/>
    <text x="820" y="409" font-size="12.5" font-weight="700" fill="#8A1F2D">TIER 3 — CIRCUIT BREAKER &amp; ROLLBACK</text>
    <text x="820" y="430" font-size="11.5" fill="#4E252A">• Policy violation, PII leakage, or SLA breach</text>
    <text x="820" y="448" font-size="11.5" fill="#4E252A">• Immediate rollback to last signed artifact</text>
    <text x="820" y="466" font-size="11.5" fill="#4E252A">• Quarantine offending tool or corpus partition</text>
    <text x="820" y="484" font-size="11.5" fill="#4E252A">• Open Sev-1 incident &amp; mandatory post-mortem</text>
  </g>
</svg>
"""

FIG3_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" width="1200" height="520" role="img" aria-label="Figure 39.3 Multi-Cloud Continuous Improvement Architecture across AWS, Azure, and Google Cloud">
  <rect width="1200" height="520" rx="12" fill="#FAF8F3"/>
  <rect x="24" y="20" width="1152" height="480" rx="10" fill="none" stroke="#D9D3C7" stroke-width="1.5"/>

  <text x="52" y="56" font-family="Georgia, serif" font-size="21" font-weight="700" fill="#17365D">Figure 39.3  Multi-Cloud Continuous Learning Stack: AWS, Azure &amp; Google Cloud</text>
  <text x="52" y="80" font-family="system-ui, sans-serif" font-size="13" fill="#4A5D73">Preserving one portable enterprise learning contract across cloud-native telemetry, evaluation, experimentation, and registry services</text>

  <!-- Shared Contract Strip -->
  <rect x="52" y="98" width="1096" height="44" rx="6" fill="#17365D"/>
  <text x="600" y="125" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#FAF8F3">PORTABLE ENTERPRISE CONTRACT: OpenTelemetry GenAI Traces · Versioned JSONL Eval Sets · Policy-as-Code Gates · GitOps Promotion</text>

  <!-- AWS Column -->
  <rect x="52" y="160" width="348" height="316" rx="8" fill="#FFFFFF" stroke="#C66B3D" stroke-width="1.8"/>
  <rect x="52" y="160" width="348" height="38" rx="8" fill="#C66B3D"/>
  <text x="226" y="184" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">AWS Continuous Learning Stack</text>
  <g font-family="system-ui, sans-serif" font-size="12" fill="#324152">
    <text x="70" y="224" font-weight="700" fill="#17365D">Telemetry &amp; Trace Capture</text>
    <text x="70" y="242">Amazon CloudWatch GenAI Observability,</text>
    <text x="70" y="258">AWS X-Ray &amp; Bedrock Invocation Logs</text>

    <text x="70" y="288" font-weight="700" fill="#17365D">Dataset &amp; Evaluation Engine</text>
    <text x="70" y="306">Amazon Bedrock Evaluations (LLM-Judge +</text>
    <text x="70" y="322">Human Workforce) &amp; SageMaker Clarify</text>

    <text x="70" y="352" font-weight="700" fill="#17365D">Prompt &amp; Release Control</text>
    <text x="70" y="370">Bedrock Prompt Management Versions,</text>
    <text x="70" y="386">AWS Step Functions &amp; CodePipeline Gates</text>

    <text x="70" y="416" font-weight="700" fill="#17365D">Canary &amp; Rollback</text>
    <text x="70" y="434">Amazon AppConfig / CloudWatch Alarms</text>
    <text x="70" y="450">auto-reverting Bedrock Agent Aliases</text>
  </g>

  <!-- Azure Column -->
  <rect x="426" y="160" width="348" height="316" rx="8" fill="#FFFFFF" stroke="#2D6A9F" stroke-width="1.8"/>
  <rect x="426" y="160" width="348" height="38" rx="8" fill="#2D6A9F"/>
  <text x="600" y="184" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">Microsoft Azure AI Foundry Stack</text>
  <g font-family="system-ui, sans-serif" font-size="12" fill="#324152">
    <text x="444" y="224" font-weight="700" fill="#17365D">Telemetry &amp; Trace Capture</text>
    <text x="444" y="242">Azure Monitor, Application Insights &amp;</text>
    <text x="444" y="258">Azure AI Foundry Tracing (OTel native)</text>

    <text x="444" y="288" font-weight="700" fill="#17365D">Dataset &amp; Evaluation Engine</text>
    <text x="444" y="306">Azure AI Evaluation SDK (Groundedness,</text>
    <text x="444" y="322">Relevance, Tool Accuracy, Risk &amp; Safety)</text>

    <text x="444" y="352" font-weight="700" fill="#17365D">Prompt &amp; Release Control</text>
    <text x="444" y="370">Foundry Prompt Flow / Agent Service</text>
    <text x="444" y="386">Versioning + GitHub Actions / Azure DevOps</text>

    <text x="444" y="416" font-weight="700" fill="#17365D">Canary &amp; Rollback</text>
    <text x="444" y="434">Azure API Management Traffic Splitting</text>
    <text x="444" y="450">&amp; Automated Content Safety Circuit Breakers</text>
  </g>

  <!-- GCP Column -->
  <rect x="800" y="160" width="348" height="316" rx="8" fill="#FFFFFF" stroke="#1E7A6D" stroke-width="1.8"/>
  <rect x="800" y="160" width="348" height="38" rx="8" fill="#1E7A6D"/>
  <text x="974" y="184" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">Google Cloud Vertex AI Stack</text>
  <g font-family="system-ui, sans-serif" font-size="12" fill="#324152">
    <text x="818" y="224" font-weight="700" fill="#17365D">Telemetry &amp; Trace Capture</text>
    <text x="818" y="242">Cloud Trace, Cloud Logging &amp; Vertex AI</text>
    <text x="818" y="258">Agent Engine / ADK OpenTelemetry Export</text>

    <text x="818" y="288" font-weight="700" fill="#17365D">Dataset &amp; Evaluation Engine</text>
    <text x="818" y="306">Vertex AI Gen AI Evaluation Service</text>
    <text x="818" y="322">(Trajectory, Tool-Use &amp; Pointwise Rubrics)</text>

    <text x="818" y="352" font-weight="700" fill="#17365D">Prompt &amp; Release Control</text>
    <text x="818" y="370">Vertex AI Prompt Management, Model</text>
    <text x="818" y="386">Registry &amp; Cloud Build / Cloud Deploy</text>

    <text x="818" y="416" font-weight="700" fill="#17365D">Canary &amp; Rollback</text>
    <text x="818" y="434">Cloud Run Revision Traffic Splitting &amp;</text>
    <text x="818" y="450">Cloud Monitoring Alert-Driven Rollback</text>
  </g>
</svg>
"""

CHAPTER_39_HTML = f"""
<p>An enterprise launches an Engineering Operations Copilot that clears every launch gate. In its first month, release-readiness briefs cut review preparation time by half, groundedness exceeds 96 percent, and tool call accuracy sits comfortably above target. Six weeks later, engineering leads begin quietly rewriting the copilot's briefs before executive reviews. Nothing crashed. No pager fired. Latency and token cost barely moved. Yet two upstream CI pipelines changed their failure payload format, a new security exception policy replaced an older Confluence page that remained indexed, and a foundation model provider rolled a minor checkpoint update that became slightly more eager to summarize around missing evidence.</p>

<p>This is the central operational truth of production agentic systems: <strong>day-one excellence decays without a disciplined learning loop</strong>. Traditional deterministic software fails loudly when an API schema changes or an assertion breaks. Enterprise AI agents degrade quietly—they keep producing fluent, well-structured prose while drifting further from operational reality. Chapters 21 through 38 established how to observe execution, evaluate quality across six levels, measure efficiency and effectiveness, align KPIs from executives to engineers, and optimize cost and latency. This chapter closes the architectural circle by turning all of that production evidence into a governed, repeatable continuous improvement engine.</p>

<h3 id="sec-1-what-you-will-learn">What you will learn</h3>
<ul>
<li>Design a seven-stage closed-loop continuous improvement architecture connecting production telemetry, failure taxonomy, living evaluation datasets, targeted engineering, regression gates, controlled rollout, and business validation.</li>
<li>Distinguish governed continuous learning from dangerous uncontrolled self-modification—and enforce clear boundaries around what may adapt automatically versus what requires human release approval.</li>
<li>Capture high-signal explicit and implicit human feedback without fatiguing enterprise users or biasing metrics.</li>
<li>Detect and contain the four dimensions of agentic drift: model drift, knowledge/corpus drift, tool/environment drift, and evaluator drift.</li>
<li>Run statistically rigorous offline shadow replays, online A/B experiments, and canary promotions across AWS, Microsoft Azure, and Google Cloud without degrading production trust.</li>
</ul>

<h2 id="sec-2-39-1-why-production-agents-require-governed-learning-loops">39.1  Why production agents require governed learning loops</h2>
<p>Enterprise environments are never static. Codebases evolve daily, policies update quarterly, SaaS schemas change without notice, user expectations rise after every successful automation, and foundation model providers release new capabilities and retire older checkpoints every few months. An agent that cannot incorporate production evidence becomes obsolete within two quarters.</p>
<p>At the same time, enterprises cannot allow production agents to rewrite their own instructions, autonomously modify their own permissions, or retrain on unvetted user interactions in real time. Uncontrolled self-modification violates auditability, introduces silent regression cascades, amplifies prompt-injection attacks into persistent behavior changes, and breaks regulatory traceability in financial services, healthcare, and regulated infrastructure.</p>
<p>The architectural answer is <strong>governed continuous improvement</strong>: production systems generate rich, structured learning signals continuously, while actual changes to prompts, retrieval indices, tool contracts, routing rules, and model checkpoints flow through versioned engineering pipelines guarded by deterministic checks, six-level evaluation gates, and progressive deployment controls.</p>

<div class="table-wrap"><table>
<thead><tr><th>Dimension</th><th>Static Deployment (No Loop)</th><th>Uncontrolled Self-Modification</th><th>Governed Learning Loop (Target)</th></tr></thead>
<tbody>
<tr><td><strong>Failure Response</strong></td><td>Ad-hoc hotfixes after executive escalation</td><td>Agent mutates prompt/memory dynamically</td><td>Clustered root-cause triage into versioned regression tests</td></tr>
<tr><td><strong>Auditability</strong></td><td>Point-in-time snapshot only</td><td>Non-reproducible behavior drift</td><td>Full GitOps lineage from trace ID → eval case → release SHA</td></tr>
<tr><td><strong>Security Risk</strong></td><td>Stale defenses against new attacks</td><td>Severe: poisoned inputs become permanent rules</td><td>Sanitized, PII-redacted datasets + adversarial gate before promotion</td></tr>
<tr><td><strong>Quality Trajectory</strong></td><td>Slow, invisible decay over months</td><td>Oscillating, unpredictable regressions</td><td>Monotonic, verified improvement measured against golden baselines</td></tr>
<tr><td><strong>Human Role</strong></td><td>Firefighting outages</td><td>Bypassed until major incident</td><td>High-leverage adjudication, policy ownership &amp; release sign-off</td></tr>
</tbody></table></div>

<h2 id="sec-3-39-2-the-seven-stage-continuous-improvement-architecture">39.2  The seven-stage continuous improvement architecture</h2>
<p>Every mature enterprise agentic platform implements the same seven-stage closed loop regardless of cloud vendor or agent framework. Each stage produces a concrete, versioned artifact that becomes the input contract for the next stage.</p>

<figure class="book-figure" data-fig-src="assets/figures/{SLUG}-fig-01.svg" data-fig-caption="Figure 39.1. The governed enterprise continuous improvement and learning loop. Production telemetry and reviewer evidence flow through failure clustering, dataset curation, engineering changes, six-level regression gates, and progressive rollout under a cross-cutting governance plane.">
<img src="assets/figures/{SLUG}-fig-01.svg" alt="Figure 39.1 Enterprise Continuous Improvement and Learning Loop" loading="lazy" width="1200" height="620" />
<figcaption>Figure 39.1. The governed enterprise continuous improvement and learning loop. Production telemetry and reviewer evidence flow through failure clustering, dataset curation, engineering changes, six-level regression gates, and progressive rollout under a cross-cutting governance plane.</figcaption>
</figure>

<div class="table-wrap"><table>
<thead><tr><th>Stage</th><th>Primary Owner</th><th>Core Activity</th><th>Versioned Output Artifact</th></tr></thead>
<tbody>
<tr><td><strong>1. Production Telemetry</strong></td><td>Platform SRE &amp; Observability</td><td>Capture correlated traces, tool receipts, guardrails, user edits, and business outcomes</td><td>Enriched OTel Trace Stream &amp; Outcome Ledger</td></tr>
<tr><td><strong>2. Failure Analysis</strong></td><td>Agent Engineers + Domain SMEs</td><td>Cluster errors by root cause (context, reasoning, tool, policy) and quantify severity</td><td>Prioritized Weekly Failure Taxonomy Report</td></tr>
<tr><td><strong>3. Eval Dataset Curation</strong></td><td>Evaluation Engineering</td><td>Convert representative failures &amp; edge cases into sanitized, labeled benchmark items</td><td>Versioned Golden Dataset Release (e.g., <code>eval-v2.14</code>)</td></tr>
<tr><td><strong>4. Targeted Engineering</strong></td><td>Agent / Data / Platform Teams</td><td>Modify the lowest-risk lever: corpus, tool schema, routing, prompt, or model</td><td>Candidate Release Bundle (PR + Artifact Manifest)</td></tr>
<tr><td><strong>5. Regression &amp; Safety Gates</strong></td><td>CI/CD &amp; Security Engineering</td><td>Run deterministic assertions, LLM judges, red-team suites, and cost/latency budgets</td><td>Signed Quality Gate Attestation</td></tr>
<tr><td><strong>6. Controlled Rollout</strong></td><td>Release Engineering</td><td>Execute shadow replay, canary cohort split (1%→10%→50%→100%), and A/B tests</td><td>Statistical Experiment Readout &amp; Promotion Decision</td></tr>
<tr><td><strong>7. Production Validation</strong></td><td>Product Owner &amp; FinOps</td><td>Verify real-world business KPI lift, check evaluator alignment, close incident tickets</td><td>Updated Baseline Scorecard &amp; Audit Record</td></tr>
</tbody></table></div>

<h2 id="sec-4-39-3-capturing-high-signal-production-feedback">39.3  Capturing high-signal production feedback</h2>
<p>Most early agent deployments rely on a solitary thumbs-up / thumbs-down button. In enterprise practice, raw thumbs ratings suffer from under-reporting (typically under 3 percent response rates), selection bias (angry users click far more often than satisfied users), and lack of diagnostic granularity—a thumbs-down does not tell an engineer whether retrieval missed a document, a tool timed out, or the formatting violated executive preferences.</p>
<p>High-performing organizations instrument <strong>four complementary feedback channels</strong> tied to the same distributed <code>trace_id</code>:</p>
<ul>
<li><strong>Implicit behavioral signals:</strong> Did the engineer copy the generated brief without modification, or rewrite 60 percent of it before posting? Did the user immediately re-prompt with corrections, abandon the workflow, or escalate manually? Edit distance and acceptance rate provide 100 percent coverage with zero user friction.</li>
<li><strong>Structured inline adjudication:</strong> When a reviewer rejects or modifies an agent's draft (such as a release-readiness decision or incident RCA), capture a single-click reason code: <em>Missing Evidence</em>, <em>Stale Source</em>, <em>Wrong Tool Action</em>, <em>Policy Violation</em>, or <em>Style/Clarity</em>.</li>
<li><strong>Downstream operational outcome joins:</strong> Link agent traces to authoritative enterprise systems 24 to 72 hours later. If the agent cleared a deployment that subsequently caused a Sev-2 rollback, that lagging operational ground truth is infinitely more valuable than an immediate thumbs-up.</li>
<li><strong>Scheduled SME calibration audits:</strong> Sample 50 to 100 stratified production traces per week—oversampling high-stakes workflows, low-confidence trajectories, and newly launched cohorts—for structured blind scoring by domain experts.</li>
</ul>

<h2 id="sec-5-39-4-failure-analysis-and-root-cause-taxonomy">39.4  Failure analysis and root-cause taxonomy</h2>
<p>Before changing a single line of a system prompt, engineering teams must classify failures rigorously. Prompt patching is the most common anti-pattern in agent engineering: teams add ten defensive sentences to a system prompt to mask a broken retrieval index or an ambiguous tool schema, creating bloated, brittle instructions that hurt unrelated tasks.</p>

<div class="table-wrap"><table>
<thead><tr><th>Failure Category</th><th>Diagnostic Trace Signature</th><th>Wrong Fix (Anti-Pattern)</th><th>Right Architectural Fix</th></tr></thead>
<tbody>
<tr><td><strong>Context / Retrieval Failure</strong></td><td>Required policy or ticket absent from top-K retrieved chunks</td><td>Add "never miss policies" to system prompt</td><td>Fix ingestion freshness, metadata filters, hybrid search, or reranker</td></tr>
<tr><td><strong>Tool Contract Ambiguity</strong></td><td>Agent passes malformed parameters or selects wrong tool repeatedly</td><td>Add long few-shot examples in main prompt</td><td>Tighten JSON schema, add enum constraints, split overloaded MCP tools</td></tr>
<tr><td><strong>Orchestration / Loop Failure</strong></td><td>Agent repeats failing tool call &gt;3 times or exceeds step budget</td><td>Increase max iterations from 8 to 25</td><td>Add deterministic retry policy, circuit breaker, or state-machine branch</td></tr>
<tr><td><strong>Policy / Authority Gap</strong></td><td>Agent attempts write action without approval or leaks scoped data</td><td>Ask model politely to check user role</td><td>Enforce external PDP/RBAC check at tool gateway before execution</td></tr>
<tr><td><strong>Reasoning / Synthesis Error</strong></td><td>All evidence present in context, yet conclusion contradicts facts</td><td>Switch to larger context window blindly</td><td>Refine decomposition prompt, add verification step, or route to stronger reasoning model</td></tr>
</tbody></table></div>

<p>Notice the hierarchy of fixes: <strong>fix deterministic data, schemas, and policy gates first; optimize orchestration second; tune prompts third; change or fine-tune models last.</strong> Deterministic fixes eliminate failure classes permanently without increasing token cost or latency.</p>

<h2 id="sec-6-39-5-living-evaluation-datasets-and-regression-flywheels">39.5  Living evaluation datasets and regression flywheels</h2>
<p>A static evaluation dataset created before launch loses half its predictive power within 90 days because real enterprise traffic constantly uncovers edge cases no engineer imagined during design. Treat your evaluation suite as a <strong>living, versioned software asset</strong> governed alongside source code.</p>
<p>Every Sev-1 or Sev-2 agent incident—and every recurring cluster from weekly failure analysis—must produce at least one sanitized, anonymized test case added to the golden regression suite before the post-mortem can be closed. Structure the living dataset into four clear partitions:</p>
<ol>
<li><strong>Core Golden Capabilities (40%):</strong> Stable, representative enterprise workflows that anchor longitudinal score comparisons across quarters.</li>
<li><strong>Production Failure Regressions (30%):</strong> Real anonymized failure traces converted into permanent regression guards so solved bugs never reappear.</li>
<li><strong>Adversarial &amp; Compliance Probes (15%):</strong> Indirect prompt injections, cross-tenant data access attempts, unauthorized tool invocations, and PII exfiltration tests.</li>
<li><strong>Fresh Traffic Holdout Slice (15%):</strong> Rotating sample from the last 14 days of production to detect emerging intent drift and prevent overfitting to historical benchmarks.</li>
</ol>
<p>Always run automated PII scrubbing and tenant secret redaction before promoting any production trace into an evaluation store, and enforce strict access controls so evaluation datasets never become an unmonitored shadow copy of sensitive enterprise records.</p>

<h2 id="sec-7-39-6-detecting-and-containing-the-four-dimensions-of-drift">39.6  Detecting and containing the four dimensions of drift</h2>
<p>Production agents sit at the intersection of four moving worlds: foundation models, enterprise knowledge, external tool APIs, and human expectations. Continuous improvement requires automated sensors for all four dimensions of drift—paired with graduated containment responses.</p>

<figure class="book-figure" data-fig-src="assets/figures/{SLUG}-fig-02.svg" data-fig-caption="Figure 39.2. The four dimensions of agentic drift and automated graduated containment. Scheduled canary probes, live statistical monitors, and judge-vs-human calibration audits feed three response tiers ranging from sprint queueing to immediate circuit-breaker rollback.">
<img src="assets/figures/{SLUG}-fig-02.svg" alt="Figure 39.2 Four Dimensions of Agentic Drift and Automated Containment" loading="lazy" width="1200" height="540" />
<figcaption>Figure 39.2. The four dimensions of agentic drift and automated graduated containment. Scheduled canary probes, live statistical monitors, and judge-vs-human calibration audits feed three response tiers ranging from sprint queueing to immediate circuit-breaker rollback.</figcaption>
</figure>

<p>Of the four dimensions, <strong>evaluator drift</strong> is the most frequently overlooked. If your automated LLM-as-a-Judge evaluator drifts out of alignment with human domain experts—or if engineering teams inadvertently optimize prompts to please the judge's stylistic preferences (Goodhart's Law) rather than real enterprise accuracy—your dashboards will turn green while user trust collapses. Guard against evaluator drift by computing Cohen's kappa (&kappa;) or Spearman correlation between automated judges and blind human SME reviews every two weeks, triggering mandatory judge recalibration whenever agreement falls below 0.80.</p>

<h2 id="sec-8-39-7-controlled-experimentation-shadow-canary-and-a-b-testing">39.7  Controlled experimentation: shadow, canary, and A/B testing</h2>
<p>Offline evaluation proves a candidate change does not violate known invariants; only controlled online experimentation proves it improves real enterprise work. Mature AgentOps teams advance significant changes—such as a new foundation model, revised orchestration graph, or updated retrieval architecture—through three progressive exposure stages:</p>
<ul>
<li><strong>Stage A — Dark-Launch Shadow Replay:</strong> Mirror 5 to 10 percent of live read-only production requests to the candidate agent asynchronously. Compare latency, token cost, tool selection, and judge-scored output quality against the live champion without exposing users to unverified responses or triggering real write side effects (mock or dry-run all mutating tools!).</li>
<li><strong>Stage B — Cohort Canary Rollout (1% → 10% → 25%):</strong> Route a controlled cohort (starting with internal power users or low-risk business units) to the candidate release. Enforce automated guardrail rollback triggers: if policy violations exceed baseline, tool error rate rises by more than 1.5 percentage points, or p95 latency breaches SLA, revert traffic automatically within 60 seconds.</li>
<li><strong>Stage C — Powered A/B Experimentation:</strong> Randomize at the <em>session or user-tenant level</em> (never split mid-conversation) until statistical power is reached for primary effectiveness KPIs (verified task completion, human acceptance rate) and secondary efficiency KPIs (cost per verified outcome, p95 latency).</li>
</ul>

<div class="table-wrap"><table>
<thead><tr><th>Change Type</th><th>Offline 6-Level Gate</th><th>Shadow Replay Required?</th><th>Online A/B Duration</th><th>Rollback SLA</th></tr></thead>
<tbody>
<tr><td><strong>Minor prompt wording / formatting</strong></td><td>Mandatory (full regression)</td><td>Optional (24h recommended)</td><td>3–5 business days</td><td>&lt; 2 minutes</td></tr>
<tr><td><strong>Retrieval chunking / reranker update</strong></td><td>Mandatory + retrieval recall check</td><td>Mandatory (48h)</td><td>5–7 business days</td><td>&lt; 5 minutes</td></tr>
<tr><td><strong>New or modified MCP write tool</strong></td><td>Mandatory + security red-team</td><td>Dry-run shadow mandatory</td><td>7–14 days + HITL required</td><td>&lt; 60 seconds (feature flag)</td></tr>
<tr><td><strong>Foundation model version swap</strong></td><td>Mandatory + full cost/latency bench</td><td>Mandatory (72h)</td><td>7–14 business days</td><td>&lt; 60 seconds (gateway route)</td></tr>
</tbody></table></div>

<h2 id="sec-9-39-8-safe-boundaries-for-memory-and-adaptation">39.8  Safe boundaries for memory and adaptation</h2>
<p>A common executive question is: <em>"Can our enterprise agents learn on the job like a senior employee?"</em> The answer requires separating <strong>scoped episodic adaptation</strong> from <strong>global behavioral mutation</strong>:</p>
<ul>
<li><strong>Safe to adapt automatically (within strict tenancy &amp; TTL bounds):</strong> Per-user formatting preferences (concise tables vs. narrative summaries), approved glossary synonyms, deterministic semantic cache entries with freshness invalidation, and verified episodic summaries of a user's own past projects stored in tenant-isolated memory.</li>
<li><strong>Never adapt automatically (must pass the governed release loop):</strong> Global system prompts, cross-tenant shared memory, tool authorization policies, HITL approval thresholds, model routing logic, and fine-tuned model weights.</li>
</ul>
<p>When an organization does choose to fine-tune or distill a smaller specialist model (for example, distilling a high-volume triage step from a frontier model onto a faster mid-tier checkpoint to cut unit cost by 65 percent), train exclusively on <strong>human-verified, PII-redacted golden traces</strong> produced by the learning loop—never on raw uncurated production logs.</p>

<h2 id="sec-10-39-9-multi-cloud-implementation-aws-azure-and-google-cloud">39.9  Multi-cloud implementation: AWS, Azure, and Google Cloud</h2>
<p>Because enterprises often operate across multiple clouds—or migrate workloads between providers as model economics shift—the continuous improvement contract must remain portable. Standardize on OpenTelemetry GenAI semantic conventions for trace export, Git-versioned JSONL schemas for evaluation datasets, and policy-as-code release gates, then map each cloud provider's native services cleanly into the loop.</p>

<figure class="book-figure" data-fig-src="assets/figures/{SLUG}-fig-03.svg" data-fig-caption="Figure 39.3. Multi-cloud continuous learning implementation across AWS, Microsoft Azure, and Google Cloud. Portable OpenTelemetry traces, versioned evaluation datasets, and GitOps gates keep learning workflows consistent across cloud-native platforms.">
<img src="assets/figures/{SLUG}-fig-03.svg" alt="Figure 39.3 Multi-Cloud Continuous Learning Stack" loading="lazy" width="1200" height="520" />
<figcaption>Figure 39.3. Multi-cloud continuous learning implementation across AWS, Microsoft Azure, and Google Cloud. Portable OpenTelemetry traces, versioned evaluation datasets, and GitOps gates keep learning workflows consistent across cloud-native platforms.</figcaption>
</figure>

<div class="table-wrap"><table>
<thead><tr><th>Learning Loop Capability</th><th>AWS Implementation</th><th>Microsoft Azure Implementation</th><th>Google Cloud Implementation</th></tr></thead>
<tbody>
<tr><td><strong>Trace &amp; Telemetry Store</strong></td><td>CloudWatch GenAI Observability + X-Ray + S3 Lake</td><td>Azure Monitor + Application Insights + Foundry Tracing</td><td>Cloud Trace + Cloud Logging + BigQuery Telemetry Lake</td></tr>
<tr><td><strong>Automated Evaluation</strong></td><td>Amazon Bedrock Evaluations + SageMaker Clarify</td><td>Azure AI Evaluation SDK + Foundry Eval Pipelines</td><td>Vertex AI Gen AI Evaluation Service (Trajectory &amp; Rubric)</td></tr>
<tr><td><strong>Human SME Review</strong></td><td>Amazon SageMaker Ground Truth / A2I</td><td>Azure AI Foundry Human Annotation &amp; Review Queues</td><td>Vertex AI Human-in-the-Loop Evaluation Workflows</td></tr>
<tr><td><strong>Prompt &amp; Artifact Registry</strong></td><td>Bedrock Prompt Management + Agent Aliases</td><td>Azure AI Foundry Prompt Flow &amp; Asset Registry</td><td>Vertex AI Prompt Management + Model Registry</td></tr>
<tr><td><strong>Canary &amp; Automated Rollback</strong></td><td>AWS AppConfig + Step Functions + CloudWatch Alarms</td><td>Azure API Management Policies + Azure DevOps Gates</td><td>Cloud Run Traffic Splitting + Cloud Deploy + Alerting</td></tr>
</tbody></table></div>

<h2 id="sec-11-39-10-worked-example-closing-the-loop-on-the-engineering-ops-copilot">39.10  Worked example: closing the loop on the Engineering Ops Copilot</h2>
<p>Return to the opening scenario of the Enterprise Engineering Operations Copilot whose release-readiness briefs quietly lost leadership trust six weeks after launch. Watch how a governed continuous improvement loop diagnoses and resolves the degradation within a single two-week sprint—without reckless prompt hacking:</p>
<ol>
<li><strong>Detection (Day 1):</strong> The live implicit-feedback dashboard flags that engineer edit distance on release-readiness briefs jumped from 14% to 41% over 10 days, while weekly canary probes detect a 9-point drop in citation groundedness.</li>
<li><strong>Failure Clustering (Day 2):</strong> Engineers pull 60 high-edit traces via OTel <code>trace_id</code>. Root-cause clustering reveals three distinct issues: (a) 48% stem from the CI tool returning a renamed JSON field <code>security_gate_status</code> instead of <code>sec_status</code>, causing silent nulls; (b) 34% stem from stale Confluence security-exception pages outranking the updated Git-backed policy doc; (c) 18% stem from the updated model summarizing missing test suites optimistically instead of flagging incomplete evidence.</li>
<li><strong>Dataset Curation (Day 3):</strong> Evaluation engineers scrub secrets and add 24 sanitized regression test cases covering malformed CI schemas, superseded policy docs, and mandatory <em>Insufficient Evidence</em> abstention rules to <code>eval-v3.4</code>.</li>
<li><strong>Targeted Engineering (Days 4–6):</strong> Instead of stuffing the system prompt, teams apply the right fix at each layer: strict Pydantic schema validation with explicit error receipts on the CI MCP server; document freshness boosting and archival exclusion in the retrieval pipeline; and a single crisp abstention rule in the prompt contract.</li>
<li><strong>Six-Level Gate &amp; Shadow Replay (Days 7–9):</strong> The candidate bundle passes 100% of deterministic tool-contract checks, raises groundedness from 87% to 97.4% on <code>eval-v3.4</code>, clears all red-team tests, and runs 48 hours of shadow traffic showing a 6% latency improvement.</li>
<li><strong>Canary &amp; Validation (Days 10–14):</strong> A 20% canary rollout across two engineering divisions cuts human edit distance back down to 11% with zero false-clearances. The platform promotes to 100%, archives the signed audit packet, and updates the quarterly executive scorecard.</li>
</ol>

<h2 id="sec-12-39-11-operating-cadence-and-organizational-ownership">39.11  Operating cadence and organizational ownership</h2>
<p>Tools alone never create a learning organization; a lightweight, predictable operating cadence does. High-performing enterprise agent teams run a <strong>three-tier improvement rhythm</strong>:</p>
<ul>
<li><strong>Daily Automated Hygiene (0 human meetings):</strong> Hourly canary probes, live drift alerts, automated PII scrubbing of sampled traces, and circuit-breaker health verification.</li>
<li><strong>Weekly Failure Triage &amp; Eval Review (45 minutes):</strong> Agent engineers, evaluation engineers, and one rotating domain SME review the top 3 failure clusters, adjudicate ambiguous traces, approve new golden test cases, and prioritize deterministic vs. prompt fixes.</li>
<li><strong>Monthly Model, Cost &amp; Governance Review (60 minutes):</strong> Platform leads, FinOps, security, and product owners review longitudinal KPI trends, evaluate newly released foundation models on the living benchmark, check judge-vs-human calibration (&kappa;), and retire stale prompts or unused tools.</li>
</ul>

<h2 id="sec-13-39-12-production-readiness-checklist">39.12  Production-readiness checklist</h2>
<div class="table-wrap"><table>
<thead><tr><th>Check ID</th><th>Continuous Improvement Readiness Criterion</th><th>Verification Evidence</th></tr></thead>
<tbody>
<tr><td><strong>CI-01</strong></td><td>Every production agent response carries a correlated <code>trace_id</code> linking telemetry, user edits, and downstream business outcomes.</td><td>Sample trace join query across OTel store and system of record</td></tr>
<tr><td><strong>CI-02</strong></td><td>Automated PII &amp; secret redaction runs before any production trace enters an evaluation dataset.</td><td>Security audit sign-off on redaction pipeline test results</td></tr>
<tr><td><strong>CI-03</strong></td><td>Zero prompts, policies, tools, or model routes can mutate automatically in production without CI/CD gate attestation.</td><td>IAM least-privilege audit + immutable artifact registry config</td></tr>
<tr><td><strong>CI-04</strong></td><td>Scheduled canary probes run at least daily across all four drift dimensions with tiered alerting.</td><td>Live monitoring dashboard &amp; simulated alert drill receipt</td></tr>
<tr><td><strong>CI-05</strong></td><td>Automated LLM judges are calibrated against blind human SME scores at least monthly (&kappa; &ge; 0.80).</td><td>Monthly evaluator calibration report</td></tr>
<tr><td><strong>CI-06</strong></td><td>Shadow replay and canary traffic splitting with automated &lt;2-minute rollback are tested before major model or prompt upgrades.</td><td>Game-day rollback drill log</td></tr>
<tr><td><strong>CI-07</strong></td><td>Every Sev-1/Sev-2 agent incident requires adding a sanitized regression test to the golden eval suite prior to closure.</td><td>Incident management workflow gate configuration</td></tr>
</tbody></table></div>

<h2 id="sec-14-chapter-summary">Chapter summary</h2>
<p>Production enterprise AI agents are living socio-technical systems operating inside constantly shifting organizations. Without a structured learning loop, quality erodes silently through model updates, stale knowledge, changing tool APIs, and uncalibrated evaluators. Yet unchecked self-modification is unacceptable in governed enterprises. By implementing the seven-stage governed continuous improvement loop—correlating production telemetry and implicit human feedback, diagnosing root causes at the right architectural layer, growing a sanitized living evaluation suite, enforcing six-level regression gates, and promoting changes through shadow replay and statistically powered canaries across AWS, Azure, or Google Cloud—enterprises turn every production execution into compounding reliability, lower unit cost, and durable organizational trust. With the full foundation, architecture, operations, observability, evaluation, KPI, optimization, and learning loops now complete, Part XI brings every layer together into a concrete end-to-end reference implementation.</p>
"""

def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    os.makedirs(DATA_DIR, exist_ok=True)

    figs = [
        (
            f"{SLUG}-fig-01.svg",
            FIG1_SVG,
            1200,
            620,
            "Figure 39.1. The governed enterprise continuous improvement and learning loop. Production telemetry and reviewer evidence flow through failure clustering, dataset curation, engineering changes, six-level regression gates, and progressive rollout under a cross-cutting governance plane.",
        ),
        (
            f"{SLUG}-fig-02.svg",
            FIG2_SVG,
            1200,
            540,
            "Figure 39.2. The four dimensions of agentic drift and automated graduated containment. Scheduled canary probes, live statistical monitors, and judge-vs-human calibration audits feed three response tiers ranging from sprint queueing to immediate circuit-breaker rollback.",
        ),
        (
            f"{SLUG}-fig-03.svg",
            FIG3_SVG,
            1200,
            520,
            "Figure 39.3. Multi-cloud continuous learning implementation across AWS, Microsoft Azure, and Google Cloud. Portable OpenTelemetry traces, versioned evaluation datasets, and GitOps gates keep learning workflows consistent across cloud-native platforms.",
        ),
    ]

    fig_entries = []
    for fname, svg, w, h, cap in figs:
        with open(os.path.join(FIG_DIR, fname), "w", encoding="utf-8") as f:
            f.write(svg.strip())
        fig_entries.append({
            "id": fname.replace(".svg", ""),
            "src": f"assets/figures/{fname}",
            "chapterSlug": SLUG,
            "chapterLabel": "Chapter 39",
            "chapterTitle": "Continuous Improvement and Learning Loops",
            "partId": "part-10",
            "width": w,
            "height": h,
            "caption": cap,
        })

    plain = re.sub(r"<[^>]+>", " ", CHAPTER_39_HTML)
    word_count = len(plain.split())
    toc = [
        {"id": "sec-1-what-you-will-learn", "title": "What you will learn", "level": 3},
        {"id": "sec-2-39-1-why-production-agents-require-governed-learning-loops", "title": "39.1  Why production agents require governed learning loops", "level": 2},
        {"id": "sec-3-39-2-the-seven-stage-continuous-improvement-architecture", "title": "39.2  The seven-stage continuous improvement architecture", "level": 2},
        {"id": "sec-4-39-3-capturing-high-signal-production-feedback", "title": "39.3  Capturing high-signal production feedback", "level": 2},
        {"id": "sec-5-39-4-failure-analysis-and-root-cause-taxonomy", "title": "39.4  Failure analysis and root-cause taxonomy", "level": 2},
        {"id": "sec-6-39-5-living-evaluation-datasets-and-regression-flywheels", "title": "39.5  Living evaluation datasets and regression flywheels", "level": 2},
        {"id": "sec-7-39-6-detecting-and-containing-the-four-dimensions-of-drift", "title": "39.6  Detecting and containing the four dimensions of drift", "level": 2},
        {"id": "sec-8-39-7-controlled-experimentation-shadow-canary-and-a-b-testing", "title": "39.7  Controlled experimentation: shadow, canary, and A/B testing", "level": 2},
        {"id": "sec-9-39-8-safe-boundaries-for-memory-and-adaptation", "title": "39.8  Safe boundaries for memory and adaptation", "level": 2},
        {"id": "sec-10-39-9-multi-cloud-implementation-aws-azure-and-google-cloud", "title": "39.9  Multi-cloud implementation: AWS, Azure, and Google Cloud", "level": 2},
        {"id": "sec-11-39-10-worked-example-closing-the-loop-on-the-engineering-ops-copilot", "title": "39.10  Worked example: closing the loop on the Engineering Ops Copilot", "level": 2},
        {"id": "sec-12-39-11-operating-cadence-and-organizational-ownership", "title": "39.11  Operating cadence and organizational ownership", "level": 2},
        {"id": "sec-13-39-12-production-readiness-checklist", "title": "39.12  Production-readiness checklist", "level": 2},
        {"id": "sec-14-chapter-summary", "title": "Chapter summary", "level": 2},
    ]

    ch39 = {
        "slug": SLUG,
        "order": 39,
        "chapterNumber": 39,
        "kind": "chapter",
        "label": "Chapter 39",
        "partId": "part-10",
        "partLabel": "PART X — CONTINUOUS IMPROVEMENT AND LEARNING LOOPS",
        "title": "Continuous Improvement and Learning Loops",
        "subtitle": "Turning production telemetry, human feedback, drift detection, and controlled experimentation into compounding enterprise agent reliability",
        "wordCount": word_count,
        "readingTimeMinutes": max(8, round(word_count / 230)),
        "figureCount": len(fig_entries),
        "learningObjectives": [
            "Design a seven-stage closed-loop continuous improvement architecture connecting production telemetry, failure taxonomy, living evaluation datasets, targeted engineering, regression gates, controlled rollout, and business validation.",
            "Distinguish governed continuous learning from dangerous uncontrolled self-modification—and enforce clear boundaries around what may adapt automatically versus what requires human release approval.",
            "Capture high-signal explicit and implicit human feedback without fatiguing enterprise users or biasing metrics.",
            "Detect and contain the four dimensions of agentic drift: model drift, knowledge/corpus drift, tool/environment drift, and evaluator drift.",
            "Run statistically rigorous offline shadow replays, online A/B experiments, and canary promotions across AWS, Microsoft Azure, and Google Cloud without degrading production trust."
        ],
        "summary": "Production enterprise AI agents degrade quietly without a governed continuous improvement loop. This chapter integrates production telemetry, structured failure analysis, living evaluation datasets, four-dimensional drift detection, shadow replay, and multi-cloud canary rollouts into a safe, auditable learning flywheel.",
        "toc": toc,
        "figures": fig_entries,
        "pdfUrl": f"pdfs/{SLUG}.pdf",
        "html": CHAPTER_39_HTML.strip(),
    }

    with open(os.path.join(DATA_DIR, f"{SLUG}.json"), "w", encoding="utf-8") as f:
        json.dump(ch39, f, ensure_ascii=False)

    idx_path = os.path.join(SCRATCH_DIR, "parsed_index.json")
    idx = json.load(open(idx_path, encoding="utf-8"))
    idx["chapters"] = [c for c in idx["chapters"] if c["slug"] != SLUG]
    idx["chapters"].append({k: v for k, v in ch39.items() if k != "html"})
    idx["chapters"].sort(key=lambda x: x["order"])
    with open(idx_path, "w", encoding="utf-8") as f:
        json.dump(idx, f, indent=2, ensure_ascii=False)

    print(f"Authored Chapter 39 ({word_count} words, {len(fig_entries)} custom SVG diagrams). Total chapters in index: {len(idx['chapters'])}")

if __name__ == "__main__":
    main()

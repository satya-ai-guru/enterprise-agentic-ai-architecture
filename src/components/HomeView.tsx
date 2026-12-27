import React from 'react';
import {
  ArrowRight,
  BookOpen,
  CheckCircle2,
  Cloud,
  Cpu,
  Download,
  FileDown,
  FlaskConical,
  Image as ImageIcon,
  Layers,
  ShieldCheck,
} from 'lucide-react';
import { BookManifest } from '../types';

interface Props {
  manifest: BookManifest;
  completedSlugs: string[];
  quizScores: Record<string, number>;
  onOpenChapter: (slug: string) => void;
  onNavigate: (view: string) => void;
}

export const HomeView: React.FC<Props> = ({
  manifest,
  completedSlugs,
  quizScores,
  onOpenChapter,
  onNavigate,
}) => {
  const { book, author, parts, chapters } = manifest;
  const totalCorrect = Object.values(quizScores).reduce((a, b) => a + b, 0);
  const progressPct = Math.round((completedSlugs.length / chapters.length) * 100);

  return (
    <div>
      {/* Editorial Cover Hero */}
      <section className="cover-hero">
        <div className="cover-hero-inner">
          <div>
            <div className="cover-kicker">{book.edition}</div>
            <h1 className="cover-h1">{book.title}</h1>
            <p className="cover-sub">{book.subtitle}</p>

            {/* Author Portrait & Identity Card */}
            <div className="cover-author-card">
              <img
                src={author.photo}
                alt={author.name}
                className="cover-author-photo"
              />
              <div>
                <div className="cover-author-name">By {author.name}</div>
                <p className="cover-author-role">{author.role}</p>
                <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginTop: 6, fontSize: '0.78rem' }}>
                  <a href={author.portfolioUrl} target="_blank" rel="noreferrer" style={{ color: '#e0ac61', fontWeight: 600 }}>
                    Executive Portfolio →
                  </a>
                  <a href={book.repoUrl} target="_blank" rel="noreferrer" style={{ color: '#a9bed3', fontWeight: 600 }}>
                    GitHub Repository →
                  </a>
                </div>
              </div>
            </div>

            <div className="cover-cta-row">
              <button
                className="btn-cover-primary"
                onClick={() => onOpenChapter('00-preface-and-introduction')}
              >
                <BookOpen size={18} /> Start Reading Book
              </button>
              <button className="btn-cover-ghost" onClick={() => onNavigate('chapters')}>
                <Layers size={17} /> Browse All 46 Chapters
              </button>
              <button className="btn-cover-ghost" onClick={() => onNavigate('labs')}>
                <FlaskConical size={17} /> Launch 5 Interactive Labs
              </button>
            </div>

            <div className="cover-stats-bar">
              <div>
                <div className="cover-stat-val">46 + 3</div>
                <div className="cover-stat-lbl">Chapters &amp; Specs</div>
              </div>
              <div>
                <div className="cover-stat-val">{book.stats.figures}</div>
                <div className="cover-stat-lbl">Diagrams &amp; Figures</div>
              </div>
              <div>
                <div className="cover-stat-val">{book.stats.questions}</div>
                <div className="cover-stat-lbl">Knowledge Checks</div>
              </div>
              <div>
                <div className="cover-stat-val">{book.stats.totalDocuments}</div>
                <div className="cover-stat-lbl">Chapter PDFs</div>
              </div>
            </div>
          </div>

          {/* 3D Editorial Book Cover */}
          <div className="book-cover-stage">
            <div
              className="book-jacket"
              onClick={() => onOpenChapter('00-preface-and-introduction')}
              style={{ cursor: 'pointer' }}
              title="Click to open Preface & Introduction"
            >
              <img src={book.coverArt} alt="Enterprise Agentic AI Architecture Cover Artwork" className="book-jacket-bg" />
              <div className="book-jacket-overlay" />
              <div className="book-jacket-top">
                <div className="book-jacket-series">G5 INFOTECH · ARCHITECTURAL MONOGRAPH</div>
                <div className="book-jacket-title">Enterprise Agentic AI Architecture</div>
                <p className="book-jacket-sub">
                  46 Chapters · 12 Parts · Reference Architectures, Security, AgentOps, Observability, 6-Level Evals, KPIs &amp; Multi-Cloud Blueprints (AWS · Azure · GCP)
                </p>
              </div>
              <div className="book-jacket-bottom">
                <div className="book-jacket-author">
                  <img src={author.photo} alt={author.name} className="book-jacket-portrait" />
                  <div>
                    <div className="book-jacket-author-name">{author.name}</div>
                    <div className="book-jacket-author-org">AI TRANSFORMATION LEADER · {author.organization.toUpperCase()}</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Reading Progress Strip (if user started reading or taking quizzes) */}
      {(completedSlugs.length > 0 || totalCorrect > 0) && (
        <div style={{ background: 'var(--bg-subtle)', borderBottom: '1px solid var(--border)', padding: '14px 24px' }}>
          <div style={{ maxWidth: 1280, margin: '0 auto', display: 'flex', flexWrap: 'wrap', alignItems: 'center', justifyContent: 'space-between', gap: 16 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 14, flex: 1, minWidth: 260 }}>
              <span style={{ fontSize: '0.84rem', fontWeight: 700, color: 'var(--ink-primary)' }}>
                Your Reading Progress: {completedSlugs.length}/{chapters.length} ({progressPct}%)
              </span>
              <div style={{ flex: 1, maxWidth: 320, height: 8, background: 'var(--border)', borderRadius: 999, overflow: 'hidden' }}>
                <div style={{ width: `${progressPct}%`, height: '100%', background: 'var(--accent)', transition: 'width 0.3s' }} />
              </div>
            </div>
            <div style={{ fontSize: '0.84rem', fontWeight: 600, color: 'var(--accent)' }}>
              Quiz Mastery: {totalCorrect} / {book.stats.questions} questions answered correctly
            </div>
          </div>
        </div>
      )}

      {/* Interactive Capabilities Showcase */}
      <section className="page-container">
        <div className="section-header">
          <div>
            <div className="section-kicker">Interactive Architecture Studio</div>
            <h2 className="section-title">Beyond Reading: Explore, Simulate, Verify &amp; Download</h2>
            <p className="section-desc">
              Every chapter pairs {(book.stats.words / 1000).toFixed(0)}k+ words of production engineering blueprints with interactive architecture simulators, end-of-chapter knowledge checks, AWS/Azure/GCP deep-dive libraries, and standalone PDFs.
            </p>
          </div>
        </div>

        <div className="feature-grid">
          <div className="card card-interactive" style={{ cursor: 'pointer' }} onClick={() => onNavigate('labs')}>
            <FlaskConical size={24} color="var(--accent)" />
            <h3 style={{ fontFamily: 'var(--font-serif)', fontSize: '1.25rem', margin: '12px 0 8px' }}>
              5 Hands-On Architecture Labs
            </h3>
            <p style={{ color: 'var(--ink-secondary)', fontSize: '0.9rem', margin: '0 0 14px' }}>
              Explore the 10-Layer Reference Stack, compare AWS Bedrock vs. Azure Foundry vs. GCP Vertex AI, step through a live OTel Agent Trace &amp; HITL simulator, test 6-Level Eval CI/CD gates, and calculate Unit Economics &amp; Maturity.
            </p>
            <span style={{ fontSize: '0.84rem', fontWeight: 700, color: 'var(--accent)', display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              Open Interactive Labs <ArrowRight size={14} />
            </span>
          </div>

          <div className="card card-interactive" style={{ cursor: 'pointer' }} onClick={() => onNavigate('resources')}>
            <Cloud size={24} color="var(--gcp)" />
            <h3 style={{ fontFamily: 'var(--font-serif)', fontSize: '1.25rem', margin: '12px 0 8px' }}>
              AWS, Azure &amp; GCP Deep-Dive Library
            </h3>
            <p style={{ color: 'var(--ink-secondary)', fontSize: '0.9rem', margin: '0 0 14px' }}>
              {book.stats.resources} verified resources curated for every chapter: official AWS Well-Architected &amp; Bedrock AgentCore docs, Azure Architecture Center &amp; Foundry, Google Cloud ADK &amp; A2A, plus top conference YouTube talks &amp; engineering blogs.
            </p>
            <span style={{ fontSize: '0.84rem', fontWeight: 700, color: 'var(--accent)', display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              Explore Cloud &amp; Video Resources <ArrowRight size={14} />
            </span>
          </div>

          <div className="card card-interactive" style={{ cursor: 'pointer' }} onClick={() => onNavigate('downloads')}>
            <Download size={24} color="var(--gold)" />
            <h3 style={{ fontFamily: 'var(--font-serif)', fontSize: '1.25rem', margin: '12px 0 8px' }}>
              {book.stats.totalDocuments} Branded Chapter PDFs
            </h3>
            <p style={{ color: 'var(--ink-secondary)', fontSize: '0.9rem', margin: '0 0 14px' }}>
              Every single chapter—including Preface, Book Blueprint, Chapters 1–46, and the Master KPI Reference—has a publication-typeset downloadable PDF complete with diagrams, tables, quiz questions, and cloud references.
            </p>
            <span style={{ fontSize: '0.84rem', fontWeight: 700, color: 'var(--accent)', display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              Open PDF Downloads Center <ArrowRight size={14} />
            </span>
          </div>
        </div>

        {/* Architectural Visual Showcase Banner */}
        <div className="art-banner-card" style={{ marginTop: 28 }}>
          <img
            src={book.heroArt}
            alt="Enterprise Agentic AI 10-Layer Architecture Illustration"
            className="art-banner-img"
          />
          <div className="art-banner-body">
            <div className="section-kicker">Core Architectural Thesis</div>
            <h3 style={{ fontFamily: 'var(--font-serif)', fontSize: '1.7rem', margin: '0 0 12px', lineHeight: 1.2 }}>
              Separate Probabilistic Intelligence from Deterministic Authority
            </h3>
            <p style={{ color: 'var(--ink-secondary)', fontSize: '0.94rem', margin: '0 0 18px', lineHeight: 1.65 }}>
              Across 12 comprehensive parts, this book demonstrates how to engineer production AI agents that enterprises can trust—uniting explicit task contracts, zero-trust MCP tool gateways, durable state execution, OpenTelemetry GenAI observability, six-level evaluation pipelines, FinOps unit economics, and governed continuous learning loops.
            </p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10 }}>
              <button className="btn-primary btn-sm" onClick={() => onOpenChapter('chapter-05-the-enterprise-agentic-ai-reference-arch')}>
                <Cpu size={15} /> Read Ch. 5 Reference Architecture
              </button>
              <button className="btn-secondary btn-sm" onClick={() => onNavigate('diagrams')}>
                <ImageIcon size={15} /> Browse {book.stats.figures} Architectural Diagrams
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Complete 12-Part Book Journey */}
      <section className="page-container" style={{ paddingTop: 12 }}>
        <div className="section-header">
          <div>
            <div className="section-kicker">Complete Curriculum · Parts I–XII</div>
            <h2 className="section-title">Explore All 46 Chapters &amp; Companion References</h2>
            <p className="section-desc">
              Jump directly into any part or chapter. Every chapter includes architectural diagrams, structured engineering tables, interactive end-of-chapter quizzes, multi-cloud resources, and a downloadable PDF.
            </p>
          </div>
          <button className="btn-secondary" onClick={() => onNavigate('chapters')}>
            Open Full Filterable Directory <ArrowRight size={16} />
          </button>
        </div>

        <div className="parts-grid">
          {parts.map((part) => {
            const partChapters = chapters.filter((c) => c.partId === part.id);
            return (
              <div key={part.id} className="part-card">
                <div className="part-card-head">
                  <div>
                    <div className="part-roman-badge">{part.roman}</div>
                    <h3 className="part-card-title">{part.title}</h3>
                  </div>
                  <span style={{ fontSize: '0.76rem', color: 'var(--ink-muted)', fontWeight: 600, whiteSpace: 'nowrap' }}>
                    {partChapters.length} {partChapters.length === 1 ? 'doc' : 'docs'}
                  </span>
                </div>

                <ul className="part-ch-list">
                  {partChapters.map((ch) => {
                    const isDone = completedSlugs.includes(ch.slug);
                    return (
                      <li key={ch.slug}>
                        <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                          <button
                            className="part-ch-row"
                            onClick={() => onOpenChapter(ch.slug)}
                            style={{ flex: 1, minWidth: 0 }}
                          >
                            <span className="part-ch-left">
                              <span className="part-ch-code">
                                {ch.chapterNumber
                                  ? `Ch ${String(ch.chapterNumber).padStart(2, '0')}`
                                  : ch.kind === 'preface'
                                  ? 'Pref'
                                  : ch.kind === 'blueprint'
                                  ? 'Map'
                                  : 'Ref'}
                              </span>
                              <span className="part-ch-name">{ch.title}</span>
                            </span>
                            <span className="part-ch-right">
                              {isDone && <CheckCircle2 size={14} color="var(--success)" />}
                              <span>{ch.readingTimeMinutes}m</span>
                            </span>
                          </button>
                          <a
                            href={ch.pdfUrl}
                            download
                            title={`Download PDF: ${ch.title}`}
                            className="icon-btn"
                            style={{ height: 30, padding: '0 8px', flexShrink: 0 }}
                          >
                            <FileDown size={13} />
                          </a>
                        </div>
                      </li>
                    );
                  })}
                </ul>
              </div>
            );
          })}
        </div>
      </section>

      {/* Multi-Cloud Portability Feature Banner */}
      <section className="page-container" style={{ paddingTop: 12 }}>
        <div className="art-banner-card">
          <div className="art-banner-body" style={{ padding: '28px 0 28px 32px' }}>
            <div className="section-kicker">Cloud-Portable Enterprise Blueprint</div>
            <h3 style={{ fontFamily: 'var(--font-serif)', fontSize: '1.65rem', margin: '0 0 12px', lineHeight: 1.2 }}>
              One Logical Architecture Across AWS, Microsoft Azure &amp; Google Cloud
            </h3>
            <p style={{ color: 'var(--ink-secondary)', fontSize: '0.94rem', margin: '0 0 18px', lineHeight: 1.65 }}>
              Preserve canonical task contracts, OpenTelemetry GenAI telemetry, Model Context Protocol (MCP) tools, Agent2Agent (A2A) interoperability, and Git-versioned eval suites while deploying natively on Amazon Bedrock AgentCore, Microsoft Foundry Agent Service, or Google Cloud Vertex AI Agent Builder &amp; ADK.
            </p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10 }}>
              <button className="btn-primary btn-sm" onClick={() => onOpenChapter('chapter-42-deployment-architecture-across-cloud-pro')}>
                <ShieldCheck size={15} /> Read Ch. 42 Multi-Cloud Deployment
              </button>
              <button className="btn-secondary btn-sm" onClick={() => onNavigate('labs')}>
                Compare AWS · Azure · GCP in Lab 2
              </button>
            </div>
          </div>
          <img
            src={book.multiCloudArt}
            alt="Multi-Cloud Enterprise Agentic AI Architecture across AWS, Azure, and Google Cloud"
            className="art-banner-img"
          />
        </div>
      </section>
    </div>
  );
};

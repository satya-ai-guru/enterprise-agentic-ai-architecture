import React, { useMemo, useState } from 'react';
import { BookOpen, CheckCircle2, FileDown, HelpCircle, Image as ImageIcon, Search } from 'lucide-react';
import { BookManifest } from '../types';

interface Props {
  manifest: BookManifest;
  completedSlugs: string[];
  quizScores: Record<string, number>;
  onOpenChapter: (slug: string) => void;
}

export const ChaptersDirectoryView: React.FC<Props> = ({
  manifest,
  completedSlugs,
  quizScores,
  onOpenChapter,
}) => {
  const [selectedPart, setSelectedPart] = useState<string>('all');
  const [query, setQuery] = useState('');

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return manifest.chapters.filter((ch) => {
      if (selectedPart !== 'all' && ch.partId !== selectedPart) return false;
      if (!q) return true;
      return (
        ch.title.toLowerCase().includes(q) ||
        ch.subtitle.toLowerCase().includes(q) ||
        ch.label.toLowerCase().includes(q) ||
        ch.summary.toLowerCase().includes(q)
      );
    });
  }, [manifest.chapters, selectedPart, query]);

  return (
    <div className="page-container">
      <div className="section-header">
        <div>
          <div className="section-kicker">Complete Table of Contents</div>
          <h1 className="section-title">All 46 Chapters &amp; Reference Specifications</h1>
          <p className="section-desc">
            Filter by Part or search across all {manifest.chapters.length} documents. Every chapter includes full text, embedded architecture figures, 4 Knowledge Check questions, curated AWS/Azure/GCP resources, and a downloadable PDF.
          </p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap', marginBottom: 18, alignItems: 'center' }}>
        <div className="mega-search" style={{ maxWidth: 420 }}>
          <Search size={16} color="var(--ink-muted)" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search chapters by topic (e.g., MCP, tracing, evals, FinOps, AWS)..."
          />
        </div>
        <span style={{ fontSize: '0.84rem', color: 'var(--ink-muted)', fontWeight: 600 }}>
          Showing {filtered.length} of {manifest.chapters.length} documents
        </span>
      </div>

      <div className="filter-pills">
        <button
          className={`filter-pill ${selectedPart === 'all' ? 'active' : ''}`}
          onClick={() => setSelectedPart('all')}
        >
          All Parts ({manifest.chapters.length})
        </button>
        {manifest.parts.map((p) => (
          <button
            key={p.id}
            className={`filter-pill ${selectedPart === p.id ? 'active' : ''}`}
            onClick={() => setSelectedPart(p.id)}
          >
            {p.roman}: {p.short}
          </button>
        ))}
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(360px, 1fr))', gap: 18 }}>
        {filtered.map((ch) => {
          const done = completedSlugs.includes(ch.slug);
          const qScore = quizScores[ch.slug];
          return (
            <div key={ch.slug} className="card card-interactive" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between', gap: 14 }}>
              <div>
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 8, marginBottom: 8 }}>
                  <span className="part-roman-badge">
                    {ch.label} · {manifest.parts.find((p) => p.id === ch.partId)?.roman}
                  </span>
                  {done && (
                    <span style={{ display: 'inline-flex', alignItems: 'center', gap: 4, fontSize: '0.74rem', fontWeight: 700, color: 'var(--success)' }}>
                      <CheckCircle2 size={14} /> Completed
                    </span>
                  )}
                </div>
                <h2
                  onClick={() => onOpenChapter(ch.slug)}
                  style={{ fontFamily: 'var(--font-serif)', fontSize: '1.25rem', margin: '0 0 8px', lineHeight: 1.25, cursor: 'pointer' }}
                >
                  {ch.title}
                </h2>
                <p style={{ fontSize: '0.86rem', color: 'var(--ink-secondary)', margin: '0 0 12px', lineHeight: 1.5 }}>
                  {ch.subtitle}
                </p>
                <div className="chapter-meta-pills">
                  <span className="meta-pill">{ch.readingTimeMinutes} min read</span>
                  <span className="meta-pill">
                    <ImageIcon size={12} /> {ch.figureCount} figs
                  </span>
                  <span className="meta-pill">
                    <HelpCircle size={12} /> {qScore !== undefined ? `${qScore}/${ch.questionCount} quiz` : `${ch.questionCount} Qs`}
                  </span>
                </div>
              </div>

              <div style={{ display: 'flex', gap: 8, paddingTop: 12, borderTop: '1px solid var(--border)' }}>
                <button className="btn-primary btn-sm" style={{ flex: 1 }} onClick={() => onOpenChapter(ch.slug)}>
                  <BookOpen size={14} /> Read Chapter
                </button>
                <a href={ch.pdfUrl} download className="btn-secondary btn-sm">
                  <FileDown size={14} /> PDF
                </a>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

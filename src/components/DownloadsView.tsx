import React, { useMemo, useState } from 'react';
import { BookOpen, FileDown, Search } from 'lucide-react';
import { BookManifest } from '../types';

interface Props {
  manifest: BookManifest;
  onOpenChapter: (slug: string) => void;
}

export const DownloadsView: React.FC<Props> = ({ manifest, onOpenChapter }) => {
  const [selectedPart, setSelectedPart] = useState<string>('all');
  const [query, setQuery] = useState('');

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return manifest.chapters.filter((ch) => {
      if (selectedPart !== 'all' && ch.partId !== selectedPart) return false;
      if (!q) return true;
      return ch.title.toLowerCase().includes(q) || ch.label.toLowerCase().includes(q);
    });
  }, [manifest.chapters, selectedPart, query]);

  return (
    <div className="page-container">
      <div className="section-header">
        <div>
          <div className="section-kicker">Offline Study &amp; Executive Distribution</div>
          <h1 className="section-title">Downloadable PDF Edition — All {manifest.chapters.length} Chapters</h1>
          <p className="section-desc">
            Every chapter is typeset as a clean, branded PDF including complete architecture prose, structured tables, high-resolution diagrams, end-of-chapter Knowledge Check questions, and verified AWS/Azure/GCP deep-dive links.
          </p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap', alignItems: 'center', marginBottom: 16 }}>
        <div className="mega-search" style={{ maxWidth: 400 }}>
          <Search size={16} color="var(--ink-muted)" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Filter downloadable chapter PDFs..."
          />
        </div>
        <span style={{ fontSize: '0.84rem', color: 'var(--ink-muted)', fontWeight: 600 }}>
          {filtered.length} PDF files ready for instant download
        </span>
      </div>

      <div className="filter-pills">
        <button className={`filter-pill ${selectedPart === 'all' ? 'active' : ''}`} onClick={() => setSelectedPart('all')}>
          All Parts ({manifest.chapters.length})
        </button>
        {manifest.parts.map((p) => (
          <button key={p.id} className={`filter-pill ${selectedPart === p.id ? 'active' : ''}`} onClick={() => setSelectedPart(p.id)}>
            {p.roman}: {p.short}
          </button>
        ))}
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
        {filtered.map((ch) => (
          <div
            key={ch.slug}
            className="card"
            style={{
              padding: '16px 20px',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              gap: 16,
              flexWrap: 'wrap',
            }}
          >
            <div style={{ flex: 1, minWidth: 260 }}>
              <div className="part-roman-badge">
                {ch.label} · {manifest.parts.find((p) => p.id === ch.partId)?.title}
              </div>
              <div style={{ fontFamily: 'var(--font-serif)', fontSize: '1.14rem', fontWeight: 700, marginTop: 3 }}>
                {ch.title}
              </div>
              <div style={{ fontSize: '0.8rem', color: 'var(--ink-muted)', marginTop: 4 }}>
                {ch.wordCount.toLocaleString()} words · {ch.figureCount} diagrams · {ch.questionCount} Knowledge Check Qs · {ch.resourceCount} cloud links
              </div>
            </div>

            <div style={{ display: 'flex', gap: 8, flexShrink: 0 }}>
              <button className="btn-secondary btn-sm" onClick={() => onOpenChapter(ch.slug)}>
                <BookOpen size={14} /> Read Online
              </button>
              <a href={ch.pdfUrl} download className="btn-primary btn-sm">
                <FileDown size={14} /> Download PDF
              </a>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

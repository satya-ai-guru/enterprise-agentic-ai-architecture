import React, { useMemo, useState } from 'react';
import { BookOpen, Search, ZoomIn } from 'lucide-react';
import { BookManifest } from '../types';

interface Props {
  manifest: BookManifest;
  onOpenChapter: (slug: string) => void;
  onOpenFigure: (fig: { src: string; caption: string }) => void;
}

export const DiagramsView: React.FC<Props> = ({ manifest, onOpenChapter, onOpenFigure }) => {
  const [selectedPart, setSelectedPart] = useState<string>('all');
  const [query, setQuery] = useState('');
  const [limit, setLimit] = useState(36);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return manifest.figures.filter((f) => {
      if (selectedPart !== 'all' && f.partId !== selectedPart) return false;
      if (!q) return true;
      return (
        f.caption.toLowerCase().includes(q) ||
        f.chapterTitle.toLowerCase().includes(q) ||
        f.chapterLabel.toLowerCase().includes(q)
      );
    });
  }, [manifest.figures, selectedPart, query]);

  const visible = filtered.slice(0, limit);

  return (
    <div className="page-container">
      <div className="section-header">
        <div>
          <div className="section-kicker">Visual Architecture Atlas</div>
          <h1 className="section-title">All {manifest.figures.length} Enterprise Architectural Diagrams</h1>
          <p className="section-desc">
            Every reference architecture, sequence flow, observability topology, evaluation pipeline, KPI hierarchy, and multi-cloud deployment blueprint across all 12 Parts—searchable and zoomable in full resolution.
          </p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap', alignItems: 'center', marginBottom: 16 }}>
        <div className="mega-search" style={{ maxWidth: 420 }}>
          <Search size={16} color="var(--ink-muted)" />
          <input
            type="text"
            value={query}
            onChange={(e) => {
              setQuery(e.target.value);
              setLimit(36);
            }}
            placeholder="Search diagrams (e.g., AWS, Azure, tracing, MCP, eval, KPI, maturity)..."
          />
        </div>
        <span style={{ fontSize: '0.84rem', color: 'var(--ink-muted)', fontWeight: 600 }}>
          Showing {visible.length} of {filtered.length} matching diagrams
        </span>
      </div>

      <div className="filter-pills">
        <button
          className={`filter-pill ${selectedPart === 'all' ? 'active' : ''}`}
          onClick={() => {
            setSelectedPart('all');
            setLimit(36);
          }}
        >
          All Parts ({manifest.figures.length})
        </button>
        {manifest.parts
          .filter((p) => manifest.figures.some((f) => f.partId === p.id))
          .map((p) => {
            const count = manifest.figures.filter((f) => f.partId === p.id).length;
            return (
              <button
                key={p.id}
                className={`filter-pill ${selectedPart === p.id ? 'active' : ''}`}
                onClick={() => {
                  setSelectedPart(p.id);
                  setLimit(36);
                }}
              >
                {p.roman}: {p.short} ({count})
              </button>
            );
          })}
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(340px, 1fr))', gap: 18 }}>
        {visible.map((fig) => (
          <div key={fig.id} className="card card-interactive" style={{ padding: 14, display: 'flex', flexDirection: 'column', gap: 10 }}>
            <div
              onClick={() => onOpenFigure({ src: fig.src, caption: fig.caption })}
              style={{
                cursor: 'zoom-in',
                background: '#ffffff',
                borderRadius: 8,
                border: '1px solid var(--border)',
                padding: 8,
                aspectRatio: '16 / 10',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                overflow: 'hidden',
              }}
            >
              <img
                src={fig.src}
                alt={fig.caption}
                loading="lazy"
                style={{ maxWidth: '100%', maxHeight: '100%', objectFit: 'contain' }}
              />
            </div>

            <div style={{ flex: 1 }}>
              <div className="part-roman-badge" style={{ marginBottom: 4 }}>
                {fig.chapterLabel} · {fig.chapterTitle}
              </div>
              <p style={{ fontSize: '0.82rem', color: 'var(--ink-secondary)', margin: 0, lineHeight: 1.45 }}>
                {fig.caption}
              </p>
            </div>

            <div style={{ display: 'flex', gap: 8, paddingTop: 8, borderTop: '1px solid var(--border)' }}>
              <button
                className="btn-secondary btn-sm"
                style={{ flex: 1 }}
                onClick={() => onOpenFigure({ src: fig.src, caption: fig.caption })}
              >
                <ZoomIn size={14} /> Full Zoom
              </button>
              <button className="btn-primary btn-sm" onClick={() => onOpenChapter(fig.chapterSlug)}>
                <BookOpen size={14} /> Chapter
              </button>
            </div>
          </div>
        ))}
      </div>

      {visible.length < filtered.length && (
        <div style={{ textAlign: 'center', marginTop: 28 }}>
          <button className="btn-primary" onClick={() => setLimit((l) => l + 48)}>
            Load More Diagrams ({filtered.length - visible.length} remaining)
          </button>
        </div>
      )}
    </div>
  );
};

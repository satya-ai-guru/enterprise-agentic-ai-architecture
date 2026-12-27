import React, { useMemo, useState } from 'react';
import { BookOpen, CheckCircle2, FileDown, Search, X } from 'lucide-react';
import { BookManifest } from '../types';

interface Props {
  manifest: BookManifest;
  completedSlugs: string[];
  currentSlug?: string;
  onSelectChapter: (slug: string) => void;
  onViewAllDirectory: () => void;
  onClose: () => void;
}

export const ChaptersMegaMenu: React.FC<Props> = ({
  manifest,
  completedSlugs,
  currentSlug,
  onSelectChapter,
  onViewAllDirectory,
  onClose,
}) => {
  const [selectedPart, setSelectedPart] = useState<string>('all');
  const [query, setQuery] = useState('');

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return manifest.chapters.filter((ch) => {
      if (q) {
        return (
          ch.title.toLowerCase().includes(q) ||
          ch.subtitle.toLowerCase().includes(q) ||
          ch.label.toLowerCase().includes(q) ||
          ch.partLabel.toLowerCase().includes(q)
        );
      }
      if (selectedPart === 'all') return true;
      return ch.partId === selectedPart;
    });
  }, [manifest.chapters, selectedPart, query]);

  return (
    <>
      <div className="chapters-mega-backdrop" onClick={onClose} aria-hidden="true" />
      <div className="chapters-mega-panel" role="dialog" aria-label="Chapters Navigation Menu">
        <div className="mega-top-bar">
          <div className="mega-search">
            <Search size={16} color="var(--ink-muted)" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Filter all 46 chapters, Preface, Blueprint & Master Reference..."
              autoFocus
            />
            {query && (
              <button
                onClick={() => setQuery('')}
                style={{ border: 'none', background: 'transparent', color: 'var(--ink-muted)', padding: 2 }}
                aria-label="Clear search"
              >
                <X size={14} />
              </button>
            )}
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <button
              className="btn-secondary btn-sm"
              onClick={() => {
                onClose();
                onViewAllDirectory();
              }}
            >
              <BookOpen size={14} /> Full Chapters Directory
            </button>
            <button className="icon-btn" onClick={onClose} aria-label="Close chapters menu">
              <X size={16} />
            </button>
          </div>
        </div>

        <div className="mega-body">
          <div className="mega-parts-col">
            <button
              className={`mega-part-btn ${selectedPart === 'all' && !query ? 'active' : ''}`}
              onClick={() => {
                setSelectedPart('all');
                setQuery('');
              }}
            >
              <span className="mega-part-roman">Complete Book</span>
              <span className="mega-part-title">All {manifest.chapters.length} Documents (12 Parts)</span>
            </button>
            {manifest.parts.map((part) => {
              const count = manifest.chapters.filter((c) => c.partId === part.id).length;
              return (
                <button
                  key={part.id}
                  className={`mega-part-btn ${selectedPart === part.id && !query ? 'active' : ''}`}
                  onClick={() => {
                    setSelectedPart(part.id);
                    setQuery('');
                  }}
                >
                  <span className="mega-part-roman">
                    {part.roman} · {count}
                  </span>
                  <span className="mega-part-title">{part.short}</span>
                </button>
              );
            })}
          </div>

          <div className="mega-chapters-col">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
              <div style={{ fontSize: '0.82rem', fontWeight: 700, color: 'var(--ink-muted)', textTransform: 'uppercase', letterSpacing: '0.06em' }}>
                {query
                  ? `${filtered.length} matching results`
                  : selectedPart === 'all'
                  ? `All ${filtered.length} Chapters & References`
                  : manifest.parts.find((p) => p.id === selectedPart)?.title}
              </div>
              <div style={{ fontSize: '0.76rem', color: 'var(--ink-muted)' }}>
                {completedSlugs.length} / {manifest.chapters.length} completed
              </div>
            </div>

            <div className="mega-chapter-grid">
              {filtered.map((ch) => {
                const done = completedSlugs.includes(ch.slug);
                const isCurrent = currentSlug === ch.slug;
                return (
                  <button
                    key={ch.slug}
                    className="mega-chapter-item"
                    style={isCurrent ? { borderColor: 'var(--accent)', background: 'var(--accent-soft)' } : undefined}
                    onClick={() => {
                      onSelectChapter(ch.slug);
                      onClose();
                    }}
                  >
                    <span className="mega-ch-num">
                      {ch.chapterNumber ? `CH ${String(ch.chapterNumber).padStart(2, '0')}` : ch.kind === 'preface' ? 'PREF' : ch.kind === 'blueprint' ? 'MAP' : 'REF'}
                    </span>
                    <div style={{ minWidth: 0, flex: 1 }}>
                      <div className="mega-ch-title" style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                        <span style={{ overflow: 'hidden', textOverflow: 'ellipsis' }}>{ch.title}</span>
                        {done && <CheckCircle2 size={14} color="var(--success)" style={{ flexShrink: 0 }} />}
                      </div>
                      <div className="mega-ch-meta">
                        {ch.readingTimeMinutes} min · {ch.figureCount} figs · {ch.questionCount} Qs ·{' '}
                        <span style={{ display: 'inline-flex', alignItems: 'center', gap: 2 }}>
                          <FileDown size={11} /> PDF
                        </span>
                      </div>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    </>
  );
};

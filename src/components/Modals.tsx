import React, { useMemo, useState } from 'react';
import { BookOpen, ExternalLink, Image as ImageIcon, PlayCircle, Search, X } from 'lucide-react';
import { BookManifest, ResourceItem } from '../types';

export const FigureLightbox: React.FC<{
  figure: { src: string; caption: string } | null;
  onClose: () => void;
}> = ({ figure, onClose }) => {
  if (!figure) return null;
  return (
    <div className="modal-backdrop" onClick={onClose} role="dialog" aria-label="Diagram Lightbox">
      <div className="modal-box" style={{ width: 'min(1180px, 100%)' }} onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <div style={{ fontWeight: 700, fontSize: '0.92rem' }}>Architectural Diagram Preview</div>
          <button className="icon-btn" onClick={onClose} aria-label="Close diagram preview">
            <X size={16} /> Close
          </button>
        </div>
        <div className="modal-body" style={{ textAlign: 'center', background: 'var(--bg-page)' }}>
          <img
            src={figure.src}
            alt={figure.caption}
            style={{ width: 'auto', maxWidth: '100%', height: 'auto', maxHeight: '74vh', objectFit: 'contain', margin: '0 auto', borderRadius: 8, background: '#ffffff', padding: 8, border: '1px solid var(--border)' }}
          />
          <p style={{ marginTop: 14, fontSize: '0.9rem', color: 'var(--ink-secondary)', maxWidth: 880, marginInline: 'auto' }}>
            {figure.caption}
          </p>
        </div>
      </div>
    </div>
  );
};

export const VideoModal: React.FC<{
  resource: ResourceItem | null;
  onClose: () => void;
}> = ({ resource, onClose }) => {
  if (!resource || !resource.youtubeId) return null;
  return (
    <div className="modal-backdrop" onClick={onClose} role="dialog" aria-label="Video Player">
      <div className="modal-box" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, minWidth: 0 }}>
            <span className={`provider-badge provider-${resource.provider}`}>{resource.provider}</span>
            <span style={{ fontWeight: 700, fontSize: '0.94rem', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
              {resource.title}
            </span>
          </div>
          <div style={{ display: 'flex', gap: 8 }}>
            <a href={resource.url} target="_blank" rel="noreferrer" className="btn-secondary btn-sm">
              <ExternalLink size={14} /> YouTube
            </a>
            <button className="icon-btn" onClick={onClose} aria-label="Close video">
              <X size={16} />
            </button>
          </div>
        </div>
        <div className="modal-body" style={{ padding: 0, background: '#000' }}>
          <div style={{ position: 'relative', paddingBottom: '56.25%', height: 0 }}>
            <iframe
              src={`https://www.youtube.com/embed/${resource.youtubeId}?autoplay=1`}
              title={resource.title}
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              allowFullScreen
              style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', border: 'none' }}
            />
          </div>
          <div style={{ padding: '16px 20px', background: 'var(--bg-surface)', color: 'var(--ink-secondary)', fontSize: '0.88rem' }}>
            {resource.description}
          </div>
        </div>
      </div>
    </div>
  );
};

export const GlobalSearchModal: React.FC<{
  open: boolean;
  manifest: BookManifest;
  onClose: () => void;
  onOpenChapter: (slug: string) => void;
  onOpenVideo: (res: ResourceItem) => void;
  onOpenFigure: (fig: { src: string; caption: string }) => void;
}> = ({ open, manifest, onClose, onOpenChapter, onOpenVideo, onOpenFigure }) => {
  const [query, setQuery] = useState('');

  const results = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) {
      return {
        chapters: manifest.chapters.slice(0, 8),
        resources: manifest.resources.slice(0, 4),
        figures: manifest.figures.slice(0, 4),
      };
    }
    return {
      chapters: manifest.chapters
        .filter(
          (c) =>
            c.title.toLowerCase().includes(q) ||
            c.subtitle.toLowerCase().includes(q) ||
            c.label.toLowerCase().includes(q) ||
            c.summary.toLowerCase().includes(q)
        )
        .slice(0, 10),
      resources: manifest.resources
        .filter(
          (r) =>
            r.title.toLowerCase().includes(q) ||
            r.description.toLowerCase().includes(q) ||
            r.provider.toLowerCase().includes(q)
        )
        .slice(0, 8),
      figures: manifest.figures
        .filter((f) => f.caption.toLowerCase().includes(q) || f.chapterTitle.toLowerCase().includes(q))
        .slice(0, 8),
    };
  }, [query, manifest]);

  if (!open) return null;

  return (
    <div className="modal-backdrop" onClick={onClose} role="dialog" aria-label="Global Book Search">
      <div className="modal-box" style={{ width: 'min(760px, 100%)' }} onClick={(e) => e.stopPropagation()}>
        <div className="modal-header" style={{ padding: '12px 16px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, flex: 1 }}>
            <Search size={18} color="var(--accent)" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search all 46 chapters, 343 diagrams, AWS/Azure/GCP guides & videos..."
              autoFocus
              style={{
                border: 'none',
                outline: 'none',
                background: 'transparent',
                color: 'var(--ink-primary)',
                width: '100%',
                fontSize: '0.96rem',
                fontFamily: 'inherit',
              }}
            />
          </div>
          <button className="icon-btn" onClick={onClose}>
            ESC
          </button>
        </div>

        <div className="modal-body" style={{ maxHeight: '72vh' }}>
          {results.chapters.length > 0 && (
            <div style={{ marginBottom: 20 }}>
              <div className="toc-heading">Chapters ({results.chapters.length})</div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                {results.chapters.map((c) => (
                  <button
                    key={c.slug}
                    className="part-ch-row"
                    style={{ border: '1px solid var(--border)' }}
                    onClick={() => {
                      onOpenChapter(c.slug);
                      onClose();
                    }}
                  >
                    <span className="part-ch-left">
                      <BookOpen size={15} color="var(--accent)" style={{ flexShrink: 0 }} />
                      <span>
                        <strong style={{ marginRight: 6 }}>{c.label}:</strong>
                        {c.title}
                      </span>
                    </span>
                    <span className="part-ch-right">{c.readingTimeMinutes}m</span>
                  </button>
                ))}
              </div>
            </div>
          )}

          {results.resources.length > 0 && (
            <div style={{ marginBottom: 20 }}>
              <div className="toc-heading">Cloud &amp; Deep-Dive Resources ({results.resources.length})</div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                {results.resources.map((r) => (
                  <div
                    key={r.id}
                    className="part-ch-row"
                    style={{ border: '1px solid var(--border)', cursor: 'pointer' }}
                    onClick={() => {
                      if (r.youtubeId) {
                        onOpenVideo(r);
                        onClose();
                      } else {
                        window.open(r.url, '_blank', 'noopener,noreferrer');
                      }
                    }}
                  >
                    <span className="part-ch-left">
                      {r.youtubeId ? <PlayCircle size={15} color="var(--danger)" /> : <ExternalLink size={15} color="var(--accent)" />}
                      <span className={`provider-badge provider-${r.provider}`}>{r.provider}</span>
                      <span style={{ fontSize: '0.86rem', fontWeight: 600 }}>{r.title}</span>
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {results.figures.length > 0 && (
            <div>
              <div className="toc-heading">Architectural Diagrams ({results.figures.length})</div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                {results.figures.map((f) => (
                  <button
                    key={f.id}
                    className="part-ch-row"
                    style={{ border: '1px solid var(--border)' }}
                    onClick={() => {
                      onOpenFigure({ src: f.src, caption: f.caption });
                      onClose();
                    }}
                  >
                    <span className="part-ch-left">
                      <ImageIcon size={15} color="var(--gold)" style={{ flexShrink: 0 }} />
                      <span style={{ fontSize: '0.84rem', whiteSpace: 'normal', textAlign: 'left' }}>
                        <strong>{f.chapterLabel}:</strong> {f.caption.slice(0, 120)}
                      </span>
                    </span>
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

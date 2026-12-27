import React, { useEffect, useRef, useState } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  Award,
  CheckCircle2,
  ExternalLink,
  FileDown,
  HelpCircle,
  PlayCircle,
  RotateCcw,
  Type,
  XCircle,
} from 'lucide-react';
import { BookManifest, ChapterFull, ResourceItem } from '../types';

interface Props {
  manifest: BookManifest;
  slug: string;
  completedSlugs: string[];
  quizScores: Record<string, number>;
  onToggleComplete: (slug: string) => void;
  onSaveQuizScore: (slug: string, score: number) => void;
  onOpenChapter: (slug: string) => void;
  onOpenFigure: (fig: { src: string; caption: string }) => void;
  onOpenVideo: (res: ResourceItem) => void;
}

export const ChapterView: React.FC<Props> = ({
  manifest,
  slug,
  completedSlugs,
  quizScores,
  onToggleComplete,
  onSaveQuizScore,
  onOpenChapter,
  onOpenFigure,
  onOpenVideo,
}) => {
  const [chapter, setChapter] = useState<ChapterFull | null>(null);
  const [loading, setLoading] = useState(true);
  const [fontScale, setFontScale] = useState<number>(1.08);
  const [readProgress, setReadProgress] = useState(0);
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [submitted, setSubmitted] = useState(false);
  const proseRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    setLoading(true);
    setAnswers({});
    setSubmitted(false);
    fetch(`data/chapters/${slug}.json`)
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((data: ChapterFull) => {
        setChapter(data);
        setLoading(false);
        window.scrollTo({ top: 0, behavior: 'instant' as ScrollBehavior });
      })
      .catch((err) => {
        console.error('Failed to load chapter:', err);
        setLoading(false);
      });
  }, [slug]);

  // Reading progress bar
  useEffect(() => {
    const onScroll = () => {
      const scrollTop = window.scrollY;
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      setReadProgress(docHeight > 0 ? Math.min(100, Math.round((scrollTop / docHeight) * 100)) : 0);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
    return () => window.removeEventListener('scroll', onScroll);
  }, [slug]);

  // Delegate clicks on rendered <figure> elements to open zoom lightbox
  useEffect(() => {
    const el = proseRef.current;
    if (!el) return;
    const handler = (e: MouseEvent) => {
      const target = e.target as HTMLElement;
      const fig = target.closest('figure.book-figure') as HTMLElement | null;
      if (fig) {
        const src = fig.getAttribute('data-fig-src');
        const caption = fig.getAttribute('data-fig-caption') || '';
        if (src) onOpenFigure({ src, caption });
      }
    };
    el.addEventListener('click', handler);
    return () => el.removeEventListener('click', handler);
  }, [chapter, onOpenFigure]);

  const chIdx = manifest.chapters.findIndex((c) => c.slug === slug);
  const prevChapter = chIdx > 0 ? manifest.chapters[chIdx - 1] : null;
  const nextChapter = chIdx >= 0 && chIdx < manifest.chapters.length - 1 ? manifest.chapters[chIdx + 1] : null;
  const isCompleted = completedSlugs.includes(slug);

  const handleSubmitQuiz = () => {
    if (!chapter) return;
    let correct = 0;
    chapter.quiz.forEach((q, idx) => {
      if (answers[idx] === q.answer) correct += 1;
    });
    setSubmitted(true);
    onSaveQuizScore(slug, correct);
  };

  if (loading || !chapter) {
    return (
      <div className="page-container" style={{ textAlign: 'center', padding: '96px 24px', color: 'var(--ink-secondary)' }}>
        <div style={{ fontFamily: 'var(--font-serif)', fontSize: '1.3rem' }}>Loading chapter manuscript...</div>
      </div>
    );
  }

  const currentScore = submitted
    ? chapter.quiz.reduce((acc, q, idx) => acc + (answers[idx] === q.answer ? 1 : 0), 0)
    : null;
  const answeredCount = Object.keys(answers).length;

  return (
    <div>
      {/* Scroll Reading Progress Track */}
      <div className="reading-progress-track">
        <div className="reading-progress-fill" style={{ width: `${readProgress}%` }} />
      </div>

      <div className="reader-layout">
        {/* Left Sidebar: Complete Book Navigator */}
        <aside className="reader-sidebar" aria-label="Book Chapters Navigation">
          <div style={{ fontSize: '0.74rem', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.08em', color: 'var(--accent)', padding: '2px 8px 10px', borderBottom: '1px solid var(--border)', marginBottom: 8 }}>
            Book Outline ({manifest.chapters.length} Docs)
          </div>
          {manifest.parts.map((part) => {
            const items = manifest.chapters.filter((c) => c.partId === part.id);
            return (
              <div key={part.id} className="sidebar-part-group">
                <div className="sidebar-part-label">{part.roman}: {part.short}</div>
                {items.map((item) => {
                  const active = item.slug === slug;
                  const done = completedSlugs.includes(item.slug);
                  return (
                    <button
                      key={item.slug}
                      className={`sidebar-ch-btn ${active ? 'active' : ''}`}
                      onClick={() => onOpenChapter(item.slug)}
                    >
                      <span style={{ fontFamily: 'var(--font-mono)', fontSize: '0.7rem', opacity: 0.78, flexShrink: 0, marginTop: 1 }}>
                        {item.chapterNumber ? String(item.chapterNumber).padStart(2, '0') : item.kind === 'preface' ? 'PR' : item.kind === 'blueprint' ? 'BP' : 'MR'}
                      </span>
                      <span style={{ flex: 1 }}>{item.title}</span>
                      {done && <CheckCircle2 size={13} color="var(--success)" style={{ flexShrink: 0, marginTop: 2 }} />}
                    </button>
                  );
                })}
              </div>
            );
          })}
        </aside>

        {/* Center Main Editorial Article */}
        <article className="reader-article">
          <header className="chapter-header-band">
            <div className="chapter-part-eyebrow">
              {chapter.partLabel || manifest.parts.find((p) => p.id === chapter.partId)?.title} · {chapter.label}
            </div>
            <h1 className="chapter-title-h1">{chapter.title}</h1>
            {chapter.subtitle && <p className="chapter-subtitle">{chapter.subtitle}</p>}

            <div className="chapter-action-bar">
              <div className="chapter-meta-pills">
                <span className="meta-pill">{chapter.wordCount.toLocaleString()} words</span>
                <span className="meta-pill">{chapter.readingTimeMinutes} min read</span>
                <span className="meta-pill">{chapter.figureCount} diagrams</span>
                <span className="meta-pill">{chapter.quiz.length} quiz Qs</span>
              </div>

              <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8, alignItems: 'center' }}>
                <button
                  className="icon-btn"
                  onClick={() => setFontScale((s) => Math.max(0.92, +(s - 0.08).toFixed(2)))}
                  title="Decrease font size"
                >
                  <Type size={13} /> A-
                </button>
                <button
                  className="icon-btn"
                  onClick={() => setFontScale((s) => Math.min(1.32, +(s + 0.08).toFixed(2)))}
                  title="Increase font size"
                >
                  <Type size={15} /> A+
                </button>
                <a href={chapter.pdfUrl} download className="btn-primary btn-sm">
                  <FileDown size={15} /> Download PDF
                </a>
                <button
                  className="btn-secondary btn-sm"
                  style={isCompleted ? { borderColor: 'var(--success)', color: 'var(--success)' } : undefined}
                  onClick={() => onToggleComplete(slug)}
                >
                  <CheckCircle2 size={15} /> {isCompleted ? 'Completed' : 'Mark Read'}
                </button>
              </div>
            </div>
          </header>

          {/* Rendered Chapter Manuscript HTML */}
          <div
            ref={proseRef}
            className="book-prose"
            style={{ ['--reader-font-size' as string]: `${fontScale}rem` }}
            dangerouslySetInnerHTML={{ __html: chapter.html }}
          />

          {/* Interactive End-of-Chapter Knowledge Check Quiz */}
          <section id="chapter-knowledge-check" className="quiz-section" aria-label="Chapter Knowledge Check">
            <div className="quiz-header">
              <div>
                <div className="section-kicker" style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                  <HelpCircle size={14} /> End-of-Chapter Knowledge Check
                </div>
                <h2 style={{ fontFamily: 'var(--font-serif)', fontSize: '1.5rem', margin: 0 }}>
                  Test Your Mastery of {chapter.label}
                </h2>
              </div>
              {quizScores[slug] !== undefined && !submitted && (
                <span className="meta-pill" style={{ background: 'var(--success-bg)', color: 'var(--success)' }}>
                  <Award size={14} /> Best score: {quizScores[slug]} / {chapter.quiz.length}
                </span>
              )}
              {submitted && currentScore !== null && (
                <span
                  className="meta-pill"
                  style={{
                    background: currentScore >= 3 ? 'var(--success-bg)' : 'var(--warn-bg)',
                    color: currentScore >= 3 ? 'var(--success)' : 'var(--warn)',
                    fontSize: '0.88rem',
                    padding: '6px 14px',
                  }}
                >
                  <Award size={15} /> Score: {currentScore} / {chapter.quiz.length} ({Math.round((currentScore / chapter.quiz.length) * 100)}%)
                </span>
              )}
            </div>

            {chapter.quiz.map((q, qIdx) => {
              const picked = answers[qIdx];
              return (
                <div key={qIdx} className="quiz-card">
                  <p className="quiz-q">
                    {qIdx + 1}. {q.q}
                  </p>
                  <div className="quiz-options">
                    {q.options.map((opt, oIdx) => {
                      let cls = 'quiz-opt';
                      if (!submitted && picked === oIdx) cls += ' selected';
                      if (submitted) {
                        if (oIdx === q.answer) cls += ' correct';
                        else if (picked === oIdx && oIdx !== q.answer) cls += ' incorrect';
                      }
                      return (
                        <button
                          key={oIdx}
                          className={cls}
                          disabled={submitted}
                          onClick={() => setAnswers((prev) => ({ ...prev, [qIdx]: oIdx }))}
                        >
                          <span style={{ fontFamily: 'var(--font-mono)', fontWeight: 700, flexShrink: 0 }}>
                            {String.fromCharCode(65 + oIdx)}.
                          </span>
                          <span style={{ flex: 1 }}>{opt}</span>
                          {submitted && oIdx === q.answer && <CheckCircle2 size={16} color="var(--success)" style={{ flexShrink: 0 }} />}
                          {submitted && picked === oIdx && oIdx !== q.answer && <XCircle size={16} color="var(--danger)" style={{ flexShrink: 0 }} />}
                        </button>
                      );
                    })}
                  </div>
                  {submitted && (
                    <div className="quiz-explanation">
                      <strong>Architectural Rationale:</strong> {q.explanation}
                    </div>
                  )}
                </div>
              );
            })}

            <div style={{ display: 'flex', gap: 12, alignItems: 'center', marginTop: 16, flexWrap: 'wrap' }}>
              {!submitted ? (
                <button
                  key="submit-quiz"
                  className="btn-primary"
                  disabled={answeredCount < chapter.quiz.length}
                  style={answeredCount < chapter.quiz.length ? { opacity: 0.55, cursor: 'not-allowed' } : undefined}
                  onClick={handleSubmitQuiz}
                >
                  Check Answers ({answeredCount}/{chapter.quiz.length} selected)
                </button>
              ) : (
                <button
                  key="retake-quiz"
                  className="btn-secondary"
                  onClick={() => {
                    setAnswers({});
                    setSubmitted(false);
                  }}
                >
                  <RotateCcw size={15} /> Retake Knowledge Check
                </button>
              )}
            </div>
          </section>

          {/* Chapter Deep-Dive Resources (AWS, Azure, GCP, YouTube & Blogs) */}
          <section id="chapter-deep-dive" style={{ marginTop: 44, paddingTop: 32, borderTop: '1px solid var(--border)' }}>
            <div className="section-kicker">Deep-Dive Engineering Resources</div>
            <h2 style={{ fontFamily: 'var(--font-serif)', fontSize: '1.5rem', margin: '0 0 8px' }}>
              AWS, Azure, GCP Guides, Talks &amp; Further Reading
            </h2>
            <p style={{ color: 'var(--ink-secondary)', fontSize: '0.9rem', margin: '0 0 20px' }}>
              Curated official cloud reference architectures, conference YouTube sessions, and practitioner engineering articles matched to {chapter.label}.
            </p>

            <div className="resource-grid">
              {chapter.resources.map((res) => (
                <div key={res.id} className="resource-card">
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 8 }}>
                      <span className={`provider-badge provider-${res.provider}`}>{res.provider}</span>
                      <span style={{ fontSize: '0.74rem', color: 'var(--ink-muted)', fontWeight: 600 }}>{res.type}</span>
                    </div>
                    <div className="resource-title">{res.title}</div>
                    <p className="resource-desc">{res.description}</p>
                  </div>

                  <div style={{ display: 'flex', gap: 8, paddingTop: 8 }}>
                    {res.youtubeId ? (
                      <>
                        <button className="btn-primary btn-sm" onClick={() => onOpenVideo(res)}>
                          <PlayCircle size={14} /> Watch Video
                        </button>
                        <a href={res.url} target="_blank" rel="noreferrer" className="btn-secondary btn-sm">
                          <ExternalLink size={13} /> Open
                        </a>
                      </>
                    ) : (
                      <a href={res.url} target="_blank" rel="noreferrer" className="btn-secondary btn-sm">
                        <ExternalLink size={14} /> Open Official Resource
                      </a>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </section>

          {/* Download & Previous/Next Chapter Footer */}
          <div style={{ marginTop: 44, paddingTop: 24, borderTop: '1px solid var(--border)', display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 14, flexWrap: 'wrap' }}>
            {prevChapter ? (
              <button className="btn-secondary" onClick={() => onOpenChapter(prevChapter.slug)} style={{ maxWidth: 320 }}>
                <ArrowLeft size={16} />
                <span style={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                  {prevChapter.label}: {prevChapter.title}
                </span>
              </button>
            ) : (
              <div />
            )}

            <a href={chapter.pdfUrl} download className="btn-secondary btn-sm">
              <FileDown size={15} /> Download {chapter.label} PDF
            </a>

            {nextChapter ? (
              <button className="btn-primary" onClick={() => onOpenChapter(nextChapter.slug)} style={{ maxWidth: 320 }}>
                <span style={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                  {nextChapter.label}: {nextChapter.title}
                </span>
                <ArrowRight size={16} />
              </button>
            ) : (
              <div />
            )}
          </div>
        </article>

        {/* Right Sticky Table of Contents */}
        <aside className="reader-toc" aria-label="On This Page">
          <div className="toc-heading">On This Page</div>
          {chapter.toc.map((entry) => (
            <a
              key={entry.id}
              href={`#${entry.id}`}
              className={`toc-link lvl-${entry.level}`}
              onClick={(e) => {
                e.preventDefault();
                document.getElementById(entry.id)?.scrollIntoView({ behavior: 'smooth' });
              }}
            >
              {entry.title}
            </a>
          ))}
          <div style={{ marginTop: 14, paddingTop: 12, borderTop: '1px solid var(--border)' }}>
            <a
              href="#chapter-knowledge-check"
              className="toc-link"
              style={{ fontWeight: 700, color: 'var(--accent)' }}
              onClick={(e) => {
                e.preventDefault();
                document.getElementById('chapter-knowledge-check')?.scrollIntoView({ behavior: 'smooth' });
              }}
            >
              Knowledge Check ({chapter.quiz.length} Qs)
            </a>
            <a
              href="#chapter-deep-dive"
              className="toc-link"
              style={{ fontWeight: 700, color: 'var(--gold)' }}
              onClick={(e) => {
                e.preventDefault();
                document.getElementById('chapter-deep-dive')?.scrollIntoView({ behavior: 'smooth' });
              }}
            >
              AWS / Azure / GCP Resources ({chapter.resources.length})
            </a>
          </div>
        </aside>
      </div>
    </div>
  );
};

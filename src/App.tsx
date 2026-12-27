import React, { useEffect, useState } from 'react';
import {
  BookOpen,
  ChevronDown,
  Cloud,
  Download,
  FlaskConical,
  Home,
  Image as ImageIcon,
  Menu,
  Moon,
  Search,
  Sun,
  X,
} from 'lucide-react';
import { BookManifest, ResourceItem } from './types';
import { HomeView } from './components/HomeView';
import { ChaptersDirectoryView } from './components/ChaptersDirectoryView';
import { ChapterView } from './components/ChapterView';
import { LabsView } from './components/LabsView';
import { DiagramsView } from './components/DiagramsView';
import { ResourcesView } from './components/ResourcesView';
import { DownloadsView } from './components/DownloadsView';
import { ChaptersMegaMenu } from './components/ChaptersMegaMenu';
import { FigureLightbox, GlobalSearchModal, VideoModal } from './components/Modals';

type RouteState =
  | { view: 'home' }
  | { view: 'chapters' }
  | { view: 'chapter'; slug: string }
  | { view: 'labs' }
  | { view: 'diagrams' }
  | { view: 'resources' }
  | { view: 'downloads' };

function parseHash(): RouteState {
  const hash = window.location.hash.replace(/^#\/?/, '');
  if (!hash || hash === 'home') return { view: 'home' };
  if (hash === 'chapters') return { view: 'chapters' };
  if (hash.startsWith('chapter/')) {
    return { view: 'chapter', slug: hash.slice('chapter/'.length).split('?')[0] };
  }
  if (hash === 'labs') return { view: 'labs' };
  if (hash === 'diagrams') return { view: 'diagrams' };
  if (hash === 'resources') return { view: 'resources' };
  if (hash === 'downloads') return { view: 'downloads' };
  return { view: 'home' };
}

export const App: React.FC = () => {
  const [manifest, setManifest] = useState<BookManifest | null>(null);
  const [route, setRoute] = useState<RouteState>(parseHash);
  const [theme, setTheme] = useState<'light' | 'dark'>(() => {
    return (localStorage.getItem('eaa-theme') as 'light' | 'dark') || 'light';
  });
  const [completedSlugs, setCompletedSlugs] = useState<string[]>(() => {
    try {
      return JSON.parse(localStorage.getItem('eaa-completed') || '[]');
    } catch {
      return [];
    }
  });
  const [quizScores, setQuizScores] = useState<Record<string, number>>(() => {
    try {
      return JSON.parse(localStorage.getItem('eaa-quiz-scores') || '{}');
    } catch {
      return {};
    }
  });

  const [chaptersMenuOpen, setChaptersMenuOpen] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [activeFigure, setActiveFigure] = useState<{ src: string; caption: string } | null>(null);
  const [activeVideo, setActiveVideo] = useState<ResourceItem | null>(null);

  useEffect(() => {
    fetch('data/manifest.json')
      .then((r) => r.json())
      .then((data: BookManifest) => setManifest(data))
      .catch((err) => console.error('Failed to load manifest:', err));
  }, []);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('eaa-theme', theme);
  }, [theme]);

  useEffect(() => {
    const onHashChange = () => {
      setRoute(parseHash());
      setChaptersMenuOpen(false);
      setMobileMenuOpen(false);
    };
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, []);

  // Global Cmd/Ctrl + K search shortcut & Escape handler
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setSearchOpen((prev) => !prev);
        setChaptersMenuOpen(false);
      } else if (e.key === 'Escape') {
        setSearchOpen(false);
        setChaptersMenuOpen(false);
        setActiveFigure(null);
        setActiveVideo(null);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  const navigate = (view: string) => {
    window.location.hash = view === 'home' ? '' : `#/${view}`;
    window.scrollTo({ top: 0, behavior: 'instant' as ScrollBehavior });
    setChaptersMenuOpen(false);
    setMobileMenuOpen(false);
  };

  const openChapter = (slug: string) => {
    window.location.hash = `#/chapter/${slug}`;
    setChaptersMenuOpen(false);
    setMobileMenuOpen(false);
  };

  const toggleComplete = (slug: string) => {
    setCompletedSlugs((prev) => {
      const next = prev.includes(slug) ? prev.filter((s) => s !== slug) : [...prev, slug];
      localStorage.setItem('eaa-completed', JSON.stringify(next));
      return next;
    });
  };

  const saveQuizScore = (slug: string, score: number) => {
    setQuizScores((prev) => {
      const next = { ...prev, [slug]: Math.max(prev[slug] ?? 0, score) };
      localStorage.setItem('eaa-quiz-scores', JSON.stringify(next));
      return next;
    });
  };

  if (!manifest) {
    return (
      <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'var(--font-serif)', fontSize: '1.3rem', color: 'var(--ink-secondary)' }}>
        Loading Enterprise Agentic AI Architecture...
      </div>
    );
  }

  return (
    <div>
      {/* Sticky Top-Level Navigation Header */}
      <header className="site-header">
        <div className="header-inner">
          <a
            href="#/"
            className="brand-mark"
            onClick={(e) => {
              e.preventDefault();
              navigate('home');
            }}
          >
            <img src={manifest.author.photo} alt={manifest.author.name} className="brand-avatar" />
            <div>
              <span className="brand-title">{manifest.book.title}</span>
              <span className="brand-sub">{manifest.author.name} · {manifest.author.organization}</span>
            </div>
          </a>

          <nav className={`main-nav ${mobileMenuOpen ? 'open' : ''}`} aria-label="Primary Navigation">
            <button
              id="nav-home"
              className={`nav-btn ${route.view === 'home' ? 'active' : ''}`}
              onClick={() => navigate('home')}
            >
              <Home size={15} /> Cover
            </button>

            {/* Chapters Menu — Explicitly Visible on Top-Level Navigation */}
            <div className="nav-item">
              <button
                id="nav-chapters"
                className={`nav-btn ${route.view === 'chapters' || route.view === 'chapter' || chaptersMenuOpen ? 'active' : ''}`}
                onClick={() => setChaptersMenuOpen((o) => !o)}
                aria-expanded={chaptersMenuOpen}
                aria-haspopup="dialog"
              >
                <BookOpen size={15} /> Chapters (46)
                <ChevronDown size={14} style={{ transform: chaptersMenuOpen ? 'rotate(180deg)' : 'none', transition: 'transform 0.15s' }} />
              </button>
            </div>

            <button
              id="nav-labs"
              className={`nav-btn ${route.view === 'labs' ? 'active' : ''}`}
              onClick={() => navigate('labs')}
            >
              <FlaskConical size={15} /> Labs
            </button>

            <button
              id="nav-diagrams"
              className={`nav-btn ${route.view === 'diagrams' ? 'active' : ''}`}
              onClick={() => navigate('diagrams')}
            >
              <ImageIcon size={15} /> Diagrams
            </button>

            <button
              id="nav-resources"
              className={`nav-btn ${route.view === 'resources' ? 'active' : ''}`}
              onClick={() => navigate('resources')}
            >
              <Cloud size={15} /> Cloud &amp; Resources
            </button>

            <button
              id="nav-downloads"
              className={`nav-btn ${route.view === 'downloads' ? 'active' : ''}`}
              onClick={() => navigate('downloads')}
            >
              <Download size={15} /> PDFs
            </button>
          </nav>

          <div className="header-actions">
            <button
              id="btn-global-search"
              className="icon-btn"
              onClick={() => {
                setSearchOpen(true);
                setChaptersMenuOpen(false);
              }}
              title="Search entire book (Ctrl/Cmd + K)"
            >
              <Search size={15} />
              <span style={{ fontSize: '0.76rem' }}>Search</span>
            </button>

            <button
              id="btn-theme-toggle"
              className="icon-btn"
              onClick={() => setTheme((t) => (t === 'light' ? 'dark' : 'light'))}
              title="Toggle light/dark reading theme"
              aria-label="Toggle theme"
            >
              {theme === 'light' ? <Moon size={16} /> : <Sun size={16} />}
            </button>

            <button
              className="icon-btn mobile-menu-btn"
              onClick={() => setMobileMenuOpen((o) => !o)}
              aria-label="Toggle navigation menu"
            >
              {mobileMenuOpen ? <X size={18} /> : <Menu size={18} />}
            </button>
          </div>
        </div>
      </header>

      {/* Top-Level Chapters Mega-Menu Overlay */}
      {chaptersMenuOpen && (
        <ChaptersMegaMenu
          manifest={manifest}
          completedSlugs={completedSlugs}
          currentSlug={route.view === 'chapter' ? route.slug : undefined}
          onSelectChapter={openChapter}
          onViewAllDirectory={() => navigate('chapters')}
          onClose={() => setChaptersMenuOpen(false)}
        />
      )}

      {/* Main Routed Content */}
      <main>
        {route.view === 'home' && (
          <HomeView
            manifest={manifest}
            completedSlugs={completedSlugs}
            quizScores={quizScores}
            onOpenChapter={openChapter}
            onNavigate={navigate}
          />
        )}

        {route.view === 'chapters' && (
          <ChaptersDirectoryView
            manifest={manifest}
            completedSlugs={completedSlugs}
            quizScores={quizScores}
            onOpenChapter={openChapter}
          />
        )}

        {route.view === 'chapter' && (
          <ChapterView
            manifest={manifest}
            slug={route.slug}
            completedSlugs={completedSlugs}
            quizScores={quizScores}
            onToggleComplete={toggleComplete}
            onSaveQuizScore={saveQuizScore}
            onOpenChapter={openChapter}
            onOpenFigure={setActiveFigure}
            onOpenVideo={setActiveVideo}
          />
        )}

        {route.view === 'labs' && <LabsView onOpenChapter={openChapter} />}

        {route.view === 'diagrams' && (
          <DiagramsView manifest={manifest} onOpenChapter={openChapter} onOpenFigure={setActiveFigure} />
        )}

        {route.view === 'resources' && <ResourcesView manifest={manifest} onOpenVideo={setActiveVideo} />}

        {route.view === 'downloads' && <DownloadsView manifest={manifest} onOpenChapter={openChapter} />}
      </main>

      {/* Editorial Footer */}
      <footer className="site-footer">
        <div className="footer-inner">
          <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
            <img
              src={manifest.author.photo}
              alt={manifest.author.name}
              style={{ width: 52, height: 52, borderRadius: '50%', objectFit: 'cover', border: '2px solid #d9a156' }}
            />
            <div>
              <div style={{ fontFamily: 'var(--font-serif)', fontSize: '1.15rem', fontWeight: 700, color: '#ffffff' }}>
                {manifest.book.title}
              </div>
              <div style={{ fontSize: '0.82rem', color: '#a9bed3' }}>
                Authored by {manifest.author.name} · {manifest.author.organization} · {manifest.book.stats.chapters} Chapters · {manifest.book.stats.figures} Diagrams · {manifest.book.stats.totalDocuments} PDFs
              </div>
            </div>
          </div>

          <div style={{ display: 'flex', alignItems: 'center', gap: 16, flexWrap: 'wrap', fontSize: '0.84rem' }}>
            <a href={manifest.author.portfolioUrl} target="_blank" rel="noreferrer" style={{ color: '#e0ac61', fontWeight: 600 }}>
              Author Profile
            </a>
            <a href={manifest.book.repoUrl} target="_blank" rel="noreferrer" style={{ color: '#cad8e6' }}>
              GitHub Repo
            </a>
            <a href={`mailto:${manifest.author.email}`} style={{ color: '#cad8e6' }}>
              {manifest.author.email}
            </a>
            <img
              src={manifest.author.logo}
              alt={manifest.author.organization}
              style={{ height: 28, background: '#ffffff', padding: '3px 8px', borderRadius: 4 }}
            />
          </div>
        </div>
      </footer>

      {/* Interactive Modals */}
      <FigureLightbox figure={activeFigure} onClose={() => setActiveFigure(null)} />
      <VideoModal resource={activeVideo} onClose={() => setActiveVideo(null)} />
      <GlobalSearchModal
        open={searchOpen}
        manifest={manifest}
        onClose={() => setSearchOpen(false)}
        onOpenChapter={openChapter}
        onOpenVideo={setActiveVideo}
        onOpenFigure={setActiveFigure}
      />
    </div>
  );
};

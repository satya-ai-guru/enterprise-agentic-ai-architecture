export interface PartMeta {
  id: string;
  roman: string;
  title: string;
  short: string;
}

export interface TocEntry {
  id: string;
  title: string;
  level: number;
}

export interface FigureEntry {
  id: string;
  src: string;
  chapterSlug: string;
  chapterLabel: string;
  chapterTitle: string;
  partId: string;
  width: number;
  height: number;
  caption: string;
}

export interface QuizQuestion {
  q: string;
  options: string[];
  answer: number;
  explanation: string;
}

export interface ResourceItem {
  id: string;
  title: string;
  provider: 'AWS' | 'Azure' | 'GCP' | 'Industry';
  type: 'Architecture Guide' | 'Cloud Docs' | 'YouTube Video' | 'Engineering Blog' | 'Security Standard';
  youtubeId?: string;
  url: string;
  description: string;
  topics: string[];
}

export interface ChapterSummary {
  slug: string;
  order: number;
  chapterNumber: number | null;
  kind: 'preface' | 'blueprint' | 'chapter' | 'reference';
  label: string;
  partId: string;
  partLabel: string;
  title: string;
  subtitle: string;
  wordCount: number;
  readingTimeMinutes: number;
  figureCount: number;
  questionCount: number;
  resourceCount: number;
  learningObjectives: string[];
  summary: string;
  pdfUrl: string;
}

export interface ChapterFull extends ChapterSummary {
  toc: TocEntry[];
  figures: FigureEntry[];
  html: string;
  quiz: QuizQuestion[];
  resources: ResourceItem[];
}

export interface BookManifest {
  book: {
    title: string;
    subtitle: string;
    edition: string;
    coverArt: string;
    heroArt: string;
    multiCloudArt: string;
    repoUrl: string;
    liveUrl: string;
    stats: {
      chapters: number;
      totalDocuments: number;
      parts: number;
      words: number;
      figures: number;
      questions: number;
      resources: number;
      labs: number;
    };
  };
  author: {
    name: string;
    role: string;
    organization: string;
    photo: string;
    logo: string;
    bio: string;
    portfolioUrl: string;
    githubUrl: string;
    email: string;
  };
  parts: PartMeta[];
  chapters: ChapterSummary[];
  resources: ResourceItem[];
  figures: FigureEntry[];
}

import React, { useMemo, useState } from 'react';
import { ExternalLink, PlayCircle, Search } from 'lucide-react';
import { BookManifest, ResourceItem } from '../types';

interface Props {
  manifest: BookManifest;
  onOpenVideo: (res: ResourceItem) => void;
}

export const ResourcesView: React.FC<Props> = ({ manifest, onOpenVideo }) => {
  const [provider, setProvider] = useState<string>('All');
  const [resType, setResType] = useState<string>('All');
  const [query, setQuery] = useState('');

  const providers = ['All', 'AWS', 'Azure', 'GCP', 'Industry'];
  const types = ['All', 'YouTube Video', 'Architecture Guide', 'Cloud Docs', 'Engineering Blog', 'Security Standard'];

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return manifest.resources.filter((r) => {
      if (provider !== 'All' && r.provider !== provider) return false;
      if (resType !== 'All' && r.type !== resType) return false;
      if (!q) return true;
      return (
        r.title.toLowerCase().includes(q) ||
        r.description.toLowerCase().includes(q) ||
        r.provider.toLowerCase().includes(q) ||
        r.topics.some((t) => t.toLowerCase().includes(q))
      );
    });
  }, [manifest.resources, provider, resType, query]);

  const countsByProvider = useMemo(() => {
    const c: Record<string, number> = { All: manifest.resources.length };
    manifest.resources.forEach((r) => {
      c[r.provider] = (c[r.provider] || 0) + 1;
    });
    return c;
  }, [manifest.resources]);

  return (
    <div className="page-container">
      <div className="section-header">
        <div>
          <div className="section-kicker">Verified Deep-Research Reference Library</div>
          <h1 className="section-title">AWS, Microsoft Azure, Google Cloud &amp; Video Deep Dives</h1>
          <p className="section-desc">
            {manifest.resources.length} authoritative architecture guides, cloud documentation hubs, conference YouTube sessions, security standards (OWASP, OpenTelemetry, A2A, MCP), and practitioner blogs mapped across every chapter of the book.
          </p>
        </div>
      </div>

      {/* Multi-Cloud Summary Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 14, marginBottom: 26 }}>
        {[
          { p: 'AWS', sub: 'Well-Architected Agentic Lens, Bedrock AgentCore, Prescriptive Guidance & re:Invent Talks' },
          { p: 'Azure', sub: 'Azure Architecture Center, Microsoft Foundry Agent Service, Evaluation SDK & Content Safety' },
          { p: 'GCP', sub: 'Vertex AI Agent Builder, Google ADK, Agent2Agent (A2A), Cloud Trace & Cloud Next Talks' },
          { p: 'Industry', sub: 'Anthropic MCP & Agents, OpenTelemetry GenAI, OWASP Top 10, Temporal, LangGraph & FinOps' },
        ].map((item) => (
          <button
            key={item.p}
            className="card card-interactive"
            style={{
              textAlign: 'left',
              padding: 16,
              borderColor: provider === item.p ? 'var(--accent)' : undefined,
              background: provider === item.p ? 'var(--accent-soft)' : undefined,
            }}
            onClick={() => setProvider(provider === item.p ? 'All' : item.p)}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
              <span className={`provider-badge provider-${item.p}`}>{item.p}</span>
              <span style={{ fontFamily: 'var(--font-mono)', fontSize: '0.8rem', fontWeight: 700, color: 'var(--ink-primary)' }}>
                {countsByProvider[item.p] || 0} resources
              </span>
            </div>
            <div style={{ fontSize: '0.82rem', color: 'var(--ink-secondary)', lineHeight: 1.45 }}>{item.sub}</div>
          </button>
        ))}
      </div>

      {/* Filters & Search */}
      <div style={{ display: 'flex', gap: 14, flexWrap: 'wrap', alignItems: 'center', marginBottom: 16 }}>
        <div className="mega-search" style={{ maxWidth: 400 }}>
          <Search size={16} color="var(--ink-muted)" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Filter resources (e.g., Bedrock, Foundry, ADK, MCP, OTel, evals)..."
          />
        </div>
        <div className="filter-pills" style={{ margin: 0 }}>
          {providers.map((p) => (
            <button key={p} className={`filter-pill ${provider === p ? 'active' : ''}`} onClick={() => setProvider(p)}>
              {p} ({countsByProvider[p] || 0})
            </button>
          ))}
        </div>
      </div>

      <div className="filter-pills">
        {types.map((t) => (
          <button key={t} className={`filter-pill ${resType === t ? 'active' : ''}`} onClick={() => setResType(t)}>
            {t}
          </button>
        ))}
      </div>

      <div className="resource-grid">
        {filtered.map((res) => (
          <div key={res.id} className="resource-card">
            <div>
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 8 }}>
                <span className={`provider-badge provider-${res.provider}`}>{res.provider}</span>
                <span style={{ fontSize: '0.74rem', color: 'var(--ink-muted)', fontWeight: 600 }}>{res.type}</span>
              </div>

              {res.youtubeId && (
                <div
                  onClick={() => onOpenVideo(res)}
                  style={{
                    position: 'relative',
                    marginTop: 10,
                    borderRadius: 8,
                    overflow: 'hidden',
                    cursor: 'pointer',
                    background: '#0f223a',
                    aspectRatio: '16 / 9',
                  }}
                >
                  <img
                    src={`https://img.youtube.com/vi/${res.youtubeId}/hqdefault.jpg`}
                    alt={res.title}
                    loading="lazy"
                    style={{ width: '100%', height: '100%', objectFit: 'cover', opacity: 0.88 }}
                  />
                  <div
                    style={{
                      position: 'absolute',
                      inset: 0,
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      background: 'rgba(10, 22, 38, 0.3)',
                    }}
                  >
                    <PlayCircle size={44} color="#ffffff" />
                  </div>
                </div>
              )}

              <div className="resource-title">{res.title}</div>
              <p className="resource-desc">{res.description}</p>
            </div>

            <div style={{ display: 'flex', gap: 8, paddingTop: 10, borderTop: '1px solid var(--border)' }}>
              {res.youtubeId ? (
                <>
                  <button className="btn-primary btn-sm" style={{ flex: 1 }} onClick={() => onOpenVideo(res)}>
                    <PlayCircle size={14} /> Watch in App
                  </button>
                  <a href={res.url} target="_blank" rel="noreferrer" className="btn-secondary btn-sm">
                    <ExternalLink size={14} /> YouTube
                  </a>
                </>
              ) : (
                <a href={res.url} target="_blank" rel="noreferrer" className="btn-secondary btn-sm" style={{ flex: 1 }}>
                  <ExternalLink size={14} /> Read Official Guide
                </a>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

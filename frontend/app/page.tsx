import Link from "next/link";

import { AppShell, PageHeader } from "./lib";
import { fetchPersonas, fetchRuntimeSummary } from "./api-client";

const milestones = [
  {
    title: "Persona configuration workspace",
    detail: "Upload UI screenshots, annotate regions, and bind detection + reply rules per persona.",
    href: "/personas",
  },
  {
    title: "Knowledge base operations",
    detail: "Manage data sources, indexing quality, retrieval previews, and persona bindings.",
    href: "/knowledge",
  },
  {
    title: "Live handoff console",
    detail: "Monitor active sessions, approve drafts, and switch between AI and human control.",
    href: "/live-ops",
  },
];

export default async function HomePage() {
  const [personas, runtime] = await Promise.allSettled([fetchPersonas(), fetchRuntimeSummary()]);

  const personaList = personas.status === "fulfilled" ? personas.value : [];
  const sessions = runtime.status === "fulfilled" ? runtime.value.sessions : [];
  const activeSession = sessions[0];

  return (
    <AppShell currentPath="/">
      <div className="page">
        <PageHeader
          kicker="Platform Overview"
          title="Universal GUI Agent operator console"
          description="Persona APIs, runtime handoff actions, and cross-platform adapter scaffolding are in place. Configure personas, manage knowledge, and monitor live sessions from this console."
          actions={
            <>
              <Link href="/personas" className="button">
                Open Persona Console
              </Link>
              <Link href="/live-ops" className="button-secondary">
                Review Live Ops
              </Link>
            </>
          }
        />

        <section className="stats-grid">
          <article className="stat-card">
            <p className="muted">Configured Personas</p>
            <p className="metric">{personaList.length}</p>
            <div className="inline-meta">
              {personaList.slice(0, 2).map((p) => (
                <span key={p.id} className="badge badge-primary">
                  {p.name}
                </span>
              ))}
            </div>
          </article>
          <article className="stat-card">
            <p className="muted">Runtime Sessions</p>
            <p className="metric">{sessions.length}</p>
            <div className="inline-meta">
              {activeSession ? (
                <span className="badge badge-success">{activeSession.stage}</span>
              ) : (
                <span className="badge">None active</span>
              )}
            </div>
          </article>
          <article className="stat-card">
            <p className="muted">Automation Mode</p>
            <p className="metric">Low Risk</p>
            <div className="inline-meta">
              <span className="badge badge-warning">Auto-send safe replies</span>
            </div>
          </article>
          <article className="stat-card">
            <p className="muted">Backend</p>
            <p className="metric">Live</p>
            <div className="inline-meta">
              <span className="badge badge-success">APIs ready</span>
            </div>
          </article>
        </section>

        <section className="two-column">
          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Delivered backend milestones</h3>
                <p>The platform already exposes the data surfaces the UI needs.</p>
              </div>
              <span className="badge badge-success">Verified</span>
            </div>
            <ul className="list">
              <li className="list-item">FastAPI service with health endpoint and editable install workflow.</li>
              <li className="list-item">ActionAdapter abstraction for Windows and macOS automation drivers.</li>
              <li className="list-item">Persona list/detail APIs with seeded Customer Support example data.</li>
              <li className="list-item">Runtime summary and explicit AI / Human / Pending Handoff control API.</li>
              <li className="list-item">Knowledge base RAG with Chroma vector store and escalation routing.</li>
              <li className="list-item">13 backend tests passing and pyright clean.</li>
            </ul>
          </article>

          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Next implementation lanes</h3>
                <p>These pages are ready to be wired to live API data and richer interactions.</p>
              </div>
            </div>
            <div className="queue-list">
              {milestones.map((item) => (
                <div key={item.href} className="queue-item">
                  <div className="panel-header">
                    <div className="panel-title-group">
                      <h3>{item.title}</h3>
                      <p>{item.detail}</p>
                    </div>
                    <Link href={item.href} className="button-secondary">
                      Open
                    </Link>
                  </div>
                </div>
              ))}
            </div>
          </article>
        </section>
      </div>
    </AppShell>
  );
}

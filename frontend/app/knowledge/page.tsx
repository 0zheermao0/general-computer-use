import { AppShell, PageHeader } from "../lib";

const sources = [
  {
    source: "FAQ import",
    type: "Document set",
    sync: "Healthy",
    lastIndexed: "5 minutes ago",
    personas: ["Customer Support"],
  },
  {
    source: "Storefront policy docs",
    type: "Website sync",
    sync: "Queued",
    lastIndexed: "1 hour ago",
    personas: ["Customer Support"],
  },
  {
    source: "Conversation history",
    type: "Connector",
    sync: "Healthy",
    lastIndexed: "2 minutes ago",
    personas: ["Customer Support"],
  },
];

const hits = [
  {
    title: "Shipping SLA policy",
    score: "0.94",
    snippet: "Orders placed before 4pm ship the same business day unless inventory is reserved.",
  },
  {
    title: "Weekend support hours",
    score: "0.89",
    snippet: "Support agents respond from 09:00 to 18:00 on weekends and escalate urgent refund cases.",
  },
];

export default function KnowledgePage() {
  return (
    <AppShell currentPath="/knowledge">
      <div className="page">
        <PageHeader
          kicker="Knowledge Operations"
          title="Knowledge base management"
          description="Control source quality, retrieval confidence, and persona bindings for safe automated replies. POST /api/knowledge/ingest to add documents; /api/knowledge/query to test retrieval."
          actions={
            <>
              <button className="button">Import source</button>
              <button className="button-secondary">Re-index all</button>
            </>
          }
        />

        <section className="stats-grid">
          <article className="stat-card">
            <p className="muted">Connected Sources</p>
            <p className="metric">{sources.length}</p>
            <span className="badge badge-primary">
              {sources.filter((s) => s.sync === "Healthy").length} healthy
            </span>
          </article>
          <article className="stat-card">
            <p className="muted">Retrieval Quality</p>
            <p className="metric">91%</p>
            <span className="badge badge-success">Stable</span>
          </article>
          <article className="stat-card">
            <p className="muted">Chunk Strategy</p>
            <p className="metric">Hybrid</p>
            <span className="badge">512 / overlap 64</span>
          </article>
          <article className="stat-card">
            <p className="muted">Cloud Usage</p>
            <p className="metric">Mixed</p>
            <span className="badge badge-warning">Sensitive data local</span>
          </article>
        </section>

        <section className="two-column">
          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Source registry</h3>
                <p>Track ingestion health, last successful index, and persona bindings.</p>
              </div>
            </div>
            <table className="data-table">
              <thead>
                <tr>
                  <th>Source</th>
                  <th>Type</th>
                  <th>Sync</th>
                  <th>Last indexed</th>
                  <th>Personas</th>
                </tr>
              </thead>
              <tbody>
                {sources.map((source) => (
                  <tr key={source.source}>
                    <td>{source.source}</td>
                    <td>{source.type}</td>
                    <td>
                      <span className={`badge ${source.sync === "Healthy" ? "badge-success" : "badge-warning"}`}>
                        {source.sync}
                      </span>
                    </td>
                    <td>{source.lastIndexed}</td>
                    <td>{source.personas.join(", ")}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </article>

          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Retrieval policy + preview</h3>
                <p>Validate what the model will see before low-risk auto-send is allowed.</p>
              </div>
              <span className="badge badge-primary">Customer Support</span>
            </div>
            <ul className="kv-list">
              <li className="kv-item">
                <strong>Namespace binding</strong>
                <p className="muted">support.default + support.policies</p>
              </li>
              <li className="kv-item">
                <strong>Escalation override</strong>
                <p className="muted">Refund, pricing, compensation always require handoff.</p>
              </li>
              <li className="kv-item">
                <strong>Question under test</strong>
                <p className="muted">"Can you confirm whether my order still ships today?"</p>
              </li>
            </ul>
            <div className="prompt-box">
              <strong>Retrieved chunks</strong>
              <pre>{hits.map((hit) => `[${hit.score}] ${hit.title}\n${hit.snippet}`).join("\n\n")}</pre>
            </div>
          </article>
        </section>
      </div>
    </AppShell>
  );
}

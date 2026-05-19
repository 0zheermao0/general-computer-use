import { AppShell, PageHeader } from "../lib";
import { fetchPersonas } from "../api-client";

export default async function PersonasPage() {
  const personas = await fetchPersonas().catch(() => []);

  const persona = personas[0];

  const assets = [
    {
      name: "Taskbar Icon",
      type: "Screenshot",
      description: "Tracks the app icon and unread badge region for quick visibility checks.",
      regions: ["badge", "focus-anchor"],
    },
    {
      name: "Main Chat Window",
      type: "Annotation",
      description: "Defines the latest-message capture area and the main action toolbar zone.",
      regions: ["latest-message", "toolbar", "input-box"],
    },
    {
      name: "Pricing Trigger Template",
      type: "Template",
      description: "Reusable visual cue for negotiation-related offers and discount patterns.",
      regions: ["offer-chip"],
    },
  ];

  const rules = [
    {
      name: "Unread Badge Ensemble",
      mode: "OmniParser + OCR + Template",
      signal: "red_dot",
      outcome: "Move runtime into Detect and capture latest message preview.",
    },
    {
      name: "Negotiation Escalation",
      mode: "Reply Policy",
      signal: "pricing / compensation / refund",
      outcome: "Switch control mode to Pending Handoff and notify operator.",
    },
    {
      name: "Safe Auto Reply",
      mode: "Knowledge Policy",
      signal: "shipping / specs / business hours",
      outcome: "Allow low-risk auto-send with audit logging.",
    },
  ];

  return (
    <AppShell currentPath="/personas">
      <div className="page">
        <PageHeader
          kicker="Persona Configuration"
          title={persona ? `${persona.name} persona workspace` : "Persona workspace"}
          description="Upload UI evidence, annotate target regions, define detection logic, and attach response / handoff policy in one operator workflow."
          actions={
            <>
              <button className="button">Publish Persona</button>
              <button className="button-secondary">Save Draft</button>
            </>
          }
        />

        <section className="stats-grid">
          <article className="stat-card">
            <p className="muted">Persona Status</p>
            <p className="metric">Active</p>
            <span
              className={`badge ${
                persona?.control_mode === "ai"
                  ? "badge-success"
                  : persona?.control_mode === "pending_handoff"
                    ? "badge-danger"
                    : "badge-warning"
              }`}
            >
              {persona?.control_mode === "ai"
                ? "AI controlled"
                : persona?.control_mode === "human"
                  ? "Human controlled"
                  : "Pending Handoff"}
            </span>
          </article>
          <article className="stat-card">
            <p className="muted">Tracked Assets</p>
            <p className="metric">3</p>
            <span className="badge badge-primary">2 annotated</span>
          </article>
          <article className="stat-card">
            <p className="muted">Detection Rules</p>
            <p className="metric">{rules.length}</p>
            <span className="badge badge-warning">1 escalation rule</span>
          </article>
          <article className="stat-card">
            <p className="muted">Total Personas</p>
            <p className="metric">{personas.length}</p>
            <span className="badge">Draft synced</span>
          </article>
        </section>

        <section className="three-column">
          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Screenshot asset library</h3>
                <p>Source screenshots and reusable templates for this persona.</p>
              </div>
              <button className="button-secondary">Upload asset</button>
            </div>
            <ul className="asset-list">
              {assets.map((asset) => (
                <li key={asset.name} className="asset-item">
                  <div className="panel-header">
                    <div className="panel-title-group">
                      <h3>{asset.name}</h3>
                      <p>{asset.description}</p>
                    </div>
                    <span className="badge badge-primary">{asset.type}</span>
                  </div>
                  <div className="asset-meta">
                    {asset.regions.map((region) => (
                      <span key={region} className="badge">
                        {region}
                      </span>
                    ))}
                  </div>
                </li>
              ))}
            </ul>
          </article>

          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Annotation canvas</h3>
                <p>Preview and mark the UI regions used by perception and reply pipelines.</p>
              </div>
              <div className="inline-actions">
                <button className="button-secondary">Switch asset</button>
                <button className="button-secondary">Add region</button>
              </div>
            </div>
            <div className="annot-canvas">
              <div className="annot-grid" />
              <div className="annot-card">
                <span className="badge badge-primary">Main Chat Window</span>
                <h3>Region mapping preview</h3>
                <p className="muted">
                  Screenshot-centered workspace with region overlays, status chips, and operator notes.
                </p>
              </div>
              <div className="region-box region-box-small">Unread badge</div>
              <div className="region-box region-box-large">Latest message capture + reply context zone</div>
            </div>
          </article>

          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Rule inspector</h3>
                <p>Detection, reply, and handoff rules attached to this persona.</p>
              </div>
            </div>
            <ul className="rule-list">
              {rules.map((rule) => (
                <li key={rule.name} className="rule-item">
                  <div className="panel-title-group">
                    <h3>{rule.name}</h3>
                    <p>{rule.outcome}</p>
                  </div>
                  <div className="rule-meta">
                    <span className="badge badge-primary">{rule.mode}</span>
                    <span className="badge">{rule.signal}</span>
                  </div>
                </li>
              ))}
            </ul>
          </article>
        </section>
      </div>
    </AppShell>
  );
}

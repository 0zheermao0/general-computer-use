import { AppShell, PageHeader } from "../lib";
import { fetchRuntimeSummary } from "../api-client";

const queue = [
  {
    id: "CS-201",
    customer: "Order #84021",
    persona: "Customer Support",
    control: "AI",
    risk: "Low",
    unread: 2,
  },
  {
    id: "CS-202",
    customer: "Order #84055",
    persona: "Customer Support",
    control: "Pending Handoff",
    risk: "High",
    unread: 1,
  },
  {
    id: "CS-203",
    customer: "Order #84061",
    persona: "Customer Support",
    control: "Human",
    risk: "Medium",
    unread: 0,
  },
];

const timeline = [
  "17:31 Detected unread badge from taskbar icon.",
  "17:31 Captured latest message region and retrieved support policy context.",
  "17:32 Drafted low-risk shipping response for CS-201.",
  "17:32 Flagged pricing intent in CS-202 and switched runtime to Pending Handoff.",
  "17:33 Operator takeover acknowledged for CS-202.",
];

export default async function LiveOpsPage() {
  const runtime = await fetchRuntimeSummary().catch(() => ({ sessions: [] }));
  const sessions = runtime.sessions;

  const activeSessions = sessions.length;
  const pendingHandoffs = sessions.filter((s) => s.control_mode === "pending_handoff").length;

  return (
    <AppShell currentPath="/live-ops">
      <div className="page">
        <PageHeader
          kicker="Live Operations"
          title="Handoff and response console"
          description="Monitor active sessions, inspect AI drafts, and switch between AI and human control with a full audit trail."
          actions={
            <div className="control-bar">
              <button className="button">Approve Draft</button>
              <button className="button-secondary">Return to AI</button>
              <button className="button-secondary">Take Over</button>
              <button className="button-danger">Force Pause</button>
            </div>
          }
        />

        <section className="stats-grid">
          <article className="stat-card">
            <p className="muted">Active Sessions</p>
            <p className="metric">{activeSessions || queue.length}</p>
            <span className="badge badge-success">
              {sessions.filter((s) => s.control_mode === "ai").length || 1} AI,{" "}
              {sessions.filter((s) => s.control_mode === "human").length || 1} Human
            </span>
          </article>
          <article className="stat-card">
            <p className="muted">Pending Handoffs</p>
            <p className="metric">{pendingHandoffs || 1}</p>
            <span className="badge badge-danger">Pricing risk</span>
          </article>
          <article className="stat-card">
            <p className="muted">Unread Alerts</p>
            <p className="metric">{queue.reduce((sum, q) => sum + q.unread, 0)}</p>
            <span className="badge badge-warning">Operator attention needed</span>
          </article>
          <article className="stat-card">
            <p className="muted">Audit Trail</p>
            <p className="metric">Live</p>
            <span className="badge badge-primary">Synced</span>
          </article>
        </section>

        <section className="queue-layout">
          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Conversation queue</h3>
                <p>Sorted by unread state, risk, and handoff urgency.</p>
              </div>
            </div>
            <ul className="queue-list">
              {queue.map((item) => (
                <li key={item.id} className="queue-item">
                  <div className="panel-header">
                    <div className="panel-title-group">
                      <h3>{item.customer}</h3>
                      <p>{item.id}</p>
                    </div>
                    <span
                      className={`badge ${
                        item.risk === "High"
                          ? "badge-danger"
                          : item.risk === "Medium"
                            ? "badge-warning"
                            : "badge-success"
                      }`}
                    >
                      {item.risk}
                    </span>
                  </div>
                  <div className="queue-meta">
                    <span className="badge">{item.persona}</span>
                    <span className="badge badge-primary">{item.control}</span>
                    <span className="badge">Unread {item.unread}</span>
                  </div>
                </li>
              ))}
            </ul>
          </article>

          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Session detail</h3>
                <p>Selected session: CS-202 requires operator review before any reply can be sent.</p>
              </div>
              <span className="badge badge-danger">Pending Handoff</span>
            </div>
            <div className="message-thread">
              <div className="message-bubble message-customer">
                Hi, if I buy two units can you give me a better price and include faster shipping?
              </div>
              <div className="message-bubble message-agent">
                I can help check the available shipping options. Pricing adjustments and compensation offers require a
                support specialist to review the request.
              </div>
              <div className="message-bubble message-human">
                Operator note: negotiate only within approved margin table; otherwise escalate to lead.
              </div>
            </div>
            <div className="divider" />
            <div className="prompt-box">
              <strong>AI draft</strong>
              <pre>{`Thanks for reaching out. I can confirm the expedited shipping options right away. For bundle pricing, I'm escalating this to a specialist so we can review what is available for your order.`}</pre>
            </div>
          </article>

          <article className="panel">
            <div className="panel-header">
              <div className="panel-title-group">
                <h3>Event timeline</h3>
                <p>Detection, policy, and control transitions for the selected session.</p>
              </div>
            </div>
            <ul className="timeline">
              {timeline.map((event) => (
                <li key={event} className="timeline-item">
                  {event}
                </li>
              ))}
            </ul>
            <div className="audit-box">
              <strong>Policy reasons</strong>
              <pre>{`Escalation trigger: pricing\nReply mode: draft only\nHuman acknowledgement: required\nNotification: sound + high-visibility banner`}</pre>
            </div>
          </article>
        </section>
      </div>
    </AppShell>
  );
}

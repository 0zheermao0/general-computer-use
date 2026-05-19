import Link from "next/link";
import type { ReactNode } from "react";

type NavItem = {
  href: string;
  label: string;
  state?: "ready" | "disabled";
};

const navItems: NavItem[] = [
  { href: "/", label: "Overview", state: "ready" },
  { href: "/personas", label: "Personas", state: "ready" },
  { href: "/knowledge", label: "Knowledge Base", state: "ready" },
  { href: "/live-ops", label: "Live Ops", state: "ready" },
  { href: "#", label: "Policies", state: "disabled" },
  { href: "#", label: "Audit", state: "disabled" },
];

export function AppShell({ currentPath, children }: { currentPath: string; children: ReactNode }) {
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">UG</div>
          <div>
            <h1>Universal GUI Agent</h1>
            <p>Persona-driven control plane for GUI detection, response automation, and human handoff.</p>
          </div>
        </div>

        <div className="nav-section">
          <p className="nav-label">Operator Console</p>
          {navItems.map((item) => {
            if (item.state === "disabled") {
              return (
                <span key={item.label} className="nav-link-disabled">
                  <span>{item.label}</span>
                  <span className="badge">Later</span>
                </span>
              );
            }

            const active = currentPath === item.href;
            return (
              <Link
                key={item.href}
                href={item.href}
                className={`nav-link${active ? " nav-link-active" : ""}`}
              >
                <span>{item.label}</span>
                {active ? <span className="badge badge-primary">Open</span> : null}
              </Link>
            );
          })}
        </div>

        <div className="nav-section">
          <p className="nav-label">Platform State</p>
          <div className="card">
            <div className="inline-meta">
              <span className="badge badge-success">Backend Ready</span>
              <span className="badge badge-warning">Stitch Blocked</span>
            </div>
            <p className="muted">
              Core APIs are live. Frontend pages are hand-authored against the agreed information architecture while
              Stitch screen generation is unavailable.
            </p>
          </div>
        </div>
      </aside>

      <main className="content">{children}</main>
    </div>
  );
}

export function PageHeader({
  kicker,
  title,
  description,
  actions,
}: {
  kicker: string;
  title: string;
  description: string;
  actions?: ReactNode;
}) {
  return (
    <header className="page-header">
      <div>
        <span className="page-kicker">{kicker}</span>
        <h2>{title}</h2>
        <p>{description}</p>
      </div>
      {actions ? <div className="header-actions">{actions}</div> : null}
    </header>
  );
}

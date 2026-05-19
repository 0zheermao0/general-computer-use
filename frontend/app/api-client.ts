const BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export type ControlMode = "ai" | "human" | "pending_handoff";

export interface Persona {
  id: string;
  name: string;
  description: string | null;
  control_mode: ControlMode;
}

export interface RuntimeStateSummary {
  persona_id: string;
  persona_name: string;
  stage: string;
  control_mode: ControlMode;
}

export interface RuntimeSummaryResponse {
  sessions: RuntimeStateSummary[];
}

export interface KnowledgeSource {
  source: string;
  type: string;
  sync: string;
  lastIndexed: string;
  personas: string[];
}

export interface RetrievalHit {
  source_id: string;
  snippet: string;
  score: number;
}

export interface KnowledgeAnswerDraft {
  question: string;
  answer: string;
  citations: RetrievalHit[];
  requires_handoff: boolean;
  reasoning: string;
}

async function get<T>(path: string): Promise<T> {
  const res = await fetch(`${BASE}${path}`, { next: { revalidate: 5 } });
  if (!res.ok) throw new Error(`GET ${path} → ${res.status}`);
  return res.json() as Promise<T>;
}

export async function fetchPersonas(): Promise<Persona[]> {
  const data = await get<{ personas: Persona[] }>("/api/personas");
  return data.personas;
}

export async function fetchRuntimeSummary(): Promise<RuntimeSummaryResponse> {
  return get<RuntimeSummaryResponse>("/api/runtime/summary");
}

export async function setControlMode(
  personaId: string,
  mode: ControlMode,
): Promise<RuntimeStateSummary> {
  const res = await fetch(`${BASE}/api/runtime/${personaId}/control`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ control_mode: mode }),
  });
  if (!res.ok) throw new Error(`POST control → ${res.status}`);
  return res.json() as Promise<RuntimeStateSummary>;
}

export async function ingestKnowledge(text: string, source: string): Promise<{ chunks_added: number }> {
  const res = await fetch(`${BASE}/api/knowledge/ingest`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text, source }),
  });
  if (!res.ok) throw new Error(`POST ingest → ${res.status}`);
  return res.json() as Promise<{ chunks_added: number }>;
}

export async function queryKnowledge(
  query: string,
  personaId: string,
  nResults = 3,
): Promise<KnowledgeAnswerDraft> {
  const res = await fetch(`${BASE}/api/knowledge/query`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query, persona_id: personaId, n_results: nResults }),
  });
  if (!res.ok) throw new Error(`POST query → ${res.status}`);
  return res.json() as Promise<KnowledgeAnswerDraft>;
}

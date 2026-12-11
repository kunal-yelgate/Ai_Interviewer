"use client";

import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import Link from "next/link";
import AppHeader from "@/components/layout/AppHeader";
import StepNav from "@/components/layout/StepNav";
import { api } from "@/lib/api";

type Suggestion = { original: string; suggestion: string; needs_more_information: boolean; accepted: boolean };

export default function ImprovePage() {
  const { workspaceId } = useParams<{ workspaceId: string }>();
  const [suggestions, setSuggestions] = useState<Suggestion[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    api<{ suggestions: Suggestion[] }>(`/workspaces/${workspaceId}/resume-suggestions`, { method: "POST" }).then((data) => setSuggestions(data.suggestions)).catch((err) => setError(err.message));
  }, [workspaceId]);

  function edit(index: number, value: string) {
    setSuggestions((items) => items.map((item, i) => i === index ? { ...item, suggestion: value } : item));
  }

  function accept(index: number) {
    setSuggestions((items) => items.map((item, i) => i === index ? { ...item, accepted: !item.accepted } : item));
  }

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ paddingTop: 30, paddingBottom: 60 }}>
        <StepNav workspaceId={workspaceId} active="improve" />
        <h1 style={{ marginTop: 24 }}>Resume improvements</h1>
        {error && <p className="error">{error}</p>}
        <div style={{ display: "grid", gap: 14 }}>
          {suggestions.map((item, index) => (
            <div className="card" style={{ padding: 20 }} key={item.original}>
              <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
                <div><span className="badge">Original</span><p>{item.original}</p></div>
                <div><span className="badge">Suggested edit</span><textarea className="field" value={item.suggestion} onChange={(e) => edit(index, e.target.value)} style={{ width: "100%", minHeight: 100, marginTop: 8, border: "1px solid #cfd2c7", borderRadius: 10, padding: 12 }} /></div>
              </div>
              {item.needs_more_information && <p className="error" style={{ marginBottom: 8 }}>More information needed: provide a real action or metric rather than inventing one.</p>}
              <button className={item.accepted ? "btn btn-primary" : "btn btn-secondary"} onClick={() => accept(index)} type="button">{item.accepted ? "Accepted" : "Accept edit"}</button>
            </div>
          ))}
        </div>
        {suggestions.length > 0 && <div style={{ display: "flex", justifyContent: "flex-end", marginTop: 18 }}><Link href={`/workspace/${workspaceId}/interview`} className="btn btn-primary" style={{ textDecoration: "none" }}>Practice interview</Link></div>}
      </section>
    </main>
  );
}

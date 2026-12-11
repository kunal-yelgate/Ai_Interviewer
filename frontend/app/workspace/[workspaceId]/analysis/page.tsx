"use client";

import { useParams } from "next/navigation";
import { useState } from "react";
import Link from "next/link";
import AppHeader from "@/components/layout/AppHeader";
import StepNav from "@/components/layout/StepNav";
import { api } from "@/lib/api";

type Analysis = {
  id: string; score: number;
  score_breakdown: { components: Record<string, number>; weights: Record<string, number>; caveat: string };
  matched_requirements: { name: string; evidence: string[] }[];
  missing_requirements: { name: string; importance: string }[];
  keyword_coverage: { present: string[]; absent: string[]; weak: string[] };
  recommendations: { priority: string; title: string; detail: string }[];
};

export default function AnalysisPage() {
  const { workspaceId } = useParams<{ workspaceId: string }>();
  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function run() {
    setLoading(true);
    setError("");
    try { setAnalysis(await api<Analysis>(`/workspaces/${workspaceId}/analysis`, { method: "POST" })); }
    catch (err) { setError(err instanceof Error ? err.message : "Analysis failed"); }
    finally { setLoading(false); }
  }

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ paddingTop: 30, paddingBottom: 60 }}>
        <StepNav workspaceId={workspaceId} active="analysis" />
        {!analysis ? (
          <div className="card" style={{ marginTop: 18, padding: 44, textAlign: "center" }}>
            <h1>Build your Job Match Estimate</h1>
            <p style={{ color: "#667064" }}>Evidence is compared with the target role using documented, reproducible weights.</p>
            {error && <p className="error">{error}</p>}
            <button className="btn btn-primary" onClick={run} disabled={loading}>{loading ? "Analysing..." : "Run analysis"}</button>
          </div>
        ) : (
          <div style={{ display: "grid", gap: 18, marginTop: 18 }}>
            <div style={{ display: "grid", gridTemplateColumns: "280px 1fr", gap: 18 }}>
              <div className="card" style={{ padding: 28, textAlign: "center" }}>
                <span className="badge">Job Match Estimate</span>
                <div style={{ fontSize: 64, fontWeight: 800, margin: "22px 0 8px" }}>{analysis.score}</div>
                <p style={{ fontSize: 12, color: "#73786f" }}>{analysis.score_breakdown.caveat}</p>
              </div>
              <div className="card" style={{ padding: 28 }}>
                <h2 style={{ marginTop: 0 }}>Score breakdown</h2>
                <div style={{ display: "grid", gap: 12 }}>
                  {Object.entries(analysis.score_breakdown.components).map(([name, value]) => (
                    <div key={name}><div style={{ display: "flex", justifyContent: "space-between", fontSize: 13 }}><span>{name.replaceAll("_", " ")}</span><strong>{value}/100 · {analysis.score_breakdown.weights[name]}%</strong></div><div className="progress" style={{ marginTop: 6 }}><div style={{ width: `${value}%` }} /></div></div>
                  ))}
                </div>
              </div>
            </div>
            <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18 }}>
              <div className="card" style={{ padding: 24 }}><h2>Matched evidence</h2>{analysis.matched_requirements.length ? analysis.matched_requirements.map((item) => <div key={item.name} style={{ borderTop: "1px solid #e5e5dc", padding: "12px 0" }}><strong>{item.name}</strong>{item.evidence.map((e) => <p key={e} style={{ color: "#667064", fontSize: 13 }}>“{e}”</p>)}</div>) : <p>No clear resume evidence was found.</p>}</div>
              <div className="card" style={{ padding: 24 }}><h2>Missing or weak evidence</h2>{analysis.missing_requirements.map((item) => <div key={item.name} style={{ borderTop: "1px solid #e5e5dc", padding: "12px 0" }}><strong>{item.name}</strong><span className="badge" style={{ marginLeft: 8 }}>{item.importance}</span></div>)}</div>
            </div>
            <div className="card" style={{ padding: 24 }}><h2>Prioritized recommendations</h2>{analysis.recommendations.map((item) => <div key={item.title} style={{ borderTop: "1px solid #e5e5dc", padding: "12px 0" }}><span className="badge">{item.priority}</span><h3 style={{ display: "inline", marginLeft: 8 }}>{item.title}</h3><p style={{ color: "#667064" }}>{item.detail}</p></div>)}</div>
            <div style={{ display: "flex", justifyContent: "flex-end" }}><Link href={`/workspace/${workspaceId}/improve`} className="btn btn-primary" style={{ textDecoration: "none" }}>Improve resume</Link></div>
          </div>
        )}
      </section>
    </main>
  );
}

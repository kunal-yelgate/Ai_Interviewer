"use client";

import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import AppHeader from "@/components/layout/AppHeader";
import { api } from "@/lib/api";

export default function InterviewReportPage() {
  const { sessionId } = useParams<{ sessionId: string }>();
  const [report, setReport] = useState<any>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<any>(`/interviews/${sessionId}/report`).then(setReport).catch((err) => setError(err.message));
  }, [sessionId]);

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ paddingTop: 30, paddingBottom: 60 }}>
        {error && <p className="error">{error}</p>}
        {report && (
          <>
            <div style={{ display: "grid", gridTemplateColumns: "260px 1fr", gap: 18 }}>
              <div className="card" style={{ padding: 28, textAlign: "center" }}><span className="badge">Overall rubric</span><div style={{ fontSize: 64, fontWeight: 800, marginTop: 20 }}>{report.overall_score}</div><p style={{ color: "#73786f" }}>AI-generated estimate</p></div>
              <div className="card" style={{ padding: 28 }}><h2 style={{ marginTop: 0 }}>Competency breakdown</h2>{report.competency_breakdown.map((item: any) => <div key={item.competency} style={{ marginBottom: 12 }}><div style={{ display: "flex", justifyContent: "space-between", fontSize: 13 }}><span>{item.competency}</span><strong>{item.score}/100</strong></div><div className="progress" style={{ marginTop: 5 }}><div style={{ width: `${item.score}%` }} /></div></div>)}</div>
            </div>
            <div className="card" style={{ padding: 28, marginTop: 18 }}><h2>Per-question feedback</h2>{report.per_question.map((item: any) => <div key={item.sequence_number} style={{ borderTop: "1px solid #e5e5dc", padding: "16px 0" }}><strong>{item.sequence_number}. {item.question}</strong>{item.evaluation && <><p><strong>Score:</strong> {item.evaluation.overall_score}/100</p><p>{item.evaluation.next_step}</p></>}</div>)}</div>
            <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18, marginTop: 18 }}>
              <div className="card" style={{ padding: 24 }}><h2>Strengths</h2>{report.strengths.length ? report.strengths.map((item: string) => <p key={item}>• {item}</p>) : <p>No submitted answer feedback yet.</p>}</div>
              <div className="card" style={{ padding: 24 }}><h2>Recommended practice</h2>{report.recommended_practice.map((item: string) => <p key={item}>• {item}</p>)}</div>
            </div>
            <p style={{ fontSize: 13, color: "#73786f", marginTop: 18 }}>{report.caveat}</p>
          </>
        )}
      </section>
    </main>
  );
}

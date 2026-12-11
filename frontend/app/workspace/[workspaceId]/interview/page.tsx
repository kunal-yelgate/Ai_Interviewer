"use client";

import { useParams } from "next/navigation";
import { useRouter } from "next/navigation";
import { useState } from "react";
import AppHeader from "@/components/layout/AppHeader";
import StepNav from "@/components/layout/StepNav";
import { api } from "@/lib/api";

export default function InterviewSetupPage() {
  const { workspaceId } = useParams<{ workspaceId: string }>();
  const router = useRouter();
  const [form, setForm] = useState({ mode: "text", interview_type: "mixed", difficulty: "intermediate", question_count: 5 });
  const [error, setError] = useState("");

  async function start(event: React.FormEvent) {
    event.preventDefault();
    setError("");
    try {
      const session = await api<{ id: string }>(`/workspaces/${workspaceId}/interviews`, { method: "POST", body: JSON.stringify(form) });
      await api(`/interviews/${session.id}/start`, { method: "POST" });
      router.push(`/workspace/${workspaceId}/interview/${session.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not start interview");
    }
  }

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ paddingTop: 30, paddingBottom: 60 }}>
        <StepNav workspaceId={workspaceId} active="interview" />
        <form onSubmit={start} className="card" style={{ maxWidth: 760, margin: "18px auto", padding: 28, display: "grid", gap: 18 }}>
          <span className="badge">Text interview</span>
          <h1 style={{ margin: 0 }}>Configure your practice round</h1>
          <div className="field"><label>Interview mode</label><select value={form.mode} onChange={(e) => setForm({ ...form, mode: e.target.value })}><option value="text">Text interview</option><option value="avatar" disabled>Avatar/video — unavailable</option></select></div>
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 14 }}>
            <div className="field"><label>Interview type</label><select value={form.interview_type} onChange={(e) => setForm({ ...form, interview_type: e.target.value })}><option value="mixed">Mixed</option><option value="technical">Technical</option><option value="behavioural">Behavioural / HR</option></select></div>
            <div className="field"><label>Difficulty</label><select value={form.difficulty} onChange={(e) => setForm({ ...form, difficulty: e.target.value })}><option value="beginner">Beginner</option><option value="intermediate">Intermediate</option><option value="advanced">Advanced</option></select></div>
          </div>
          <div className="field"><label>Question count</label><select value={form.question_count} onChange={(e) => setForm({ ...form, question_count: Number(e.target.value) })}><option value={3}>3 questions · 10 minutes</option><option value={5}>5 questions · 15 minutes</option><option value={8}>8 questions · 25 minutes</option></select></div>
          {error && <p className="error">{error}</p>}
          <button className="btn btn-primary" type="submit">Start text interview</button>
        </form>
      </section>
    </main>
  );
}

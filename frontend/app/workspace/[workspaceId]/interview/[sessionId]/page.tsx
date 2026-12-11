"use client";

import { useParams, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import AppHeader from "@/components/layout/AppHeader";
import { api } from "@/lib/api";

type Question = { id: string; sequence_number: number; question_text: string; category: string; competency: string };
type Session = { id: string; status: string; question_count: number; answered_count: number; current_question: Question | null };

export default function InterviewRoomPage() {
  const params = useParams<{ workspaceId: string; sessionId: string }>();
  const router = useRouter();
  const [session, setSession] = useState<Session | null>(null);
  const [answer, setAnswer] = useState("");
  const [feedback, setFeedback] = useState<any>(null);
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  async function load() {
    try { setSession(await api<Session>(`/interviews/${params.sessionId}`)); }
    catch (err) { setError(err instanceof Error ? err.message : "Could not load session"); }
  }

  useEffect(() => { load(); }, [params.sessionId]);

  async function submit(event: React.FormEvent) {
    event.preventDefault();
    if (!session?.current_question) return;
    setSubmitting(true);
    setError("");
    try {
      const result = await api<{ evaluation: any }>(`/interviews/${params.sessionId}/answers`, { method: "POST", body: JSON.stringify({ question_id: session.current_question.id, answer_text: answer }) });
      setFeedback(result.evaluation);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Answer could not be saved");
    } finally {
      setSubmitting(false);
    }
  }

  async function next() {
    setFeedback(null);
    setAnswer("");
    try {
      await load();
      const state = await api<Session>(`/interviews/${params.sessionId}`);
      if (state.answered_count >= state.question_count) {
        await api(`/interviews/${params.sessionId}/complete`, { method: "POST" });
        router.push(`/workspace/${params.workspaceId}/interview/${params.sessionId}/report`);
      }
    } catch (err) { setError(err instanceof Error ? err.message : "Could not advance"); }
  }

  async function complete() {
    await api(`/interviews/${params.sessionId}/complete`, { method: "POST" });
    router.push(`/workspace/${params.workspaceId}/interview/${params.sessionId}/report`);
  }

  const progress = session ? Math.round((session.answered_count / session.question_count) * 100) : 0;

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ maxWidth: 820, paddingTop: 30, paddingBottom: 60 }}>
        {session && (
          <>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 8 }}><span className="badge">Text interview</span><strong>{session.answered_count} / {session.question_count}</strong></div>
            <div className="progress"><div style={{ width: `${progress}%` }} /></div>
            <div className="card" style={{ padding: 30, marginTop: 18 }}>
              {session.current_question ? (
                <>
                  <span className="badge">{session.current_question.category}</span>
                  <h1 style={{ fontSize: 30, lineHeight: 1.25 }}>{session.current_question.question_text}</h1>
                  <p style={{ color: "#667064" }}>Competency: {session.current_question.competency}</p>
                  <form onSubmit={submit}>
                    <div className="field"><label htmlFor="answer">Your answer</label><textarea id="answer" value={answer} onChange={(e) => setAnswer(e.target.value)} disabled={!!feedback} placeholder="Structure your answer with context, action, reasoning, and an honest outcome..." /></div>
                    {error && <p className="error">{error}</p>}
                    {!feedback && <button className="btn btn-primary" type="submit" disabled={submitting || answer.trim().length < 10} style={{ width: "100%", marginTop: 14 }}>{submitting ? "Evaluating..." : "Submit answer"}</button>}
                  </form>
                  {feedback && (
                    <div style={{ marginTop: 18, borderTop: "1px solid #e5e5dc", paddingTop: 18 }}>
                      <h2>Answer feedback · {feedback.overall_score}/100</h2>
                      <p><strong>Next step:</strong> {feedback.next_step}</p>
                      {feedback.strengths?.length > 0 && <p><strong>Strengths:</strong> {feedback.strengths.join(" ")}</p>}
                      {feedback.gaps?.length > 0 && <p><strong>Improve:</strong> {feedback.gaps.join(" ")}</p>}
                      <p style={{ fontSize: 13, color: "#73786f" }}>{feedback.sample_answer_outline}</p>
                      <button className="btn btn-primary" onClick={next} style={{ marginTop: 8 }}>{session.answered_count + 1 >= session.question_count ? "View report" : "Next question"}</button>
                    </div>
                  )}
                </>
              ) : (
                <div style={{ textAlign: "center" }}><h1>Interview complete</h1><button className="btn btn-primary" onClick={complete}>View report</button></div>
              )}
            </div>
          </>
        )}
      </section>
    </main>
  );
}

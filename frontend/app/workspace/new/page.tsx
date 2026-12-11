"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import AppHeader from "@/components/layout/AppHeader";
import { api } from "@/lib/api";

export default function NewWorkspacePage() {
  const router = useRouter();
  const [form, setForm] = useState({ role_title: "", company_name: "", job_description: "", experience_level: "entry-level" });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(event: React.FormEvent) {
    event.preventDefault();
    setError("");
    setLoading(true);
    try {
      const workspace = await api<{ id: string }>("/workspaces", { method: "POST", body: JSON.stringify(form) });
      router.push(`/workspace/${workspace.id}/resume`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not create workspace");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ maxWidth: 760, paddingTop: 42, paddingBottom: 60 }}>
        <span className="badge">New workspace</span>
        <h1>Target role</h1>
        <form onSubmit={submit} className="card" style={{ padding: 28, display: "grid", gap: 18 }}>
          <div className="field"><label htmlFor="role">Target job title *</label><input id="role" required value={form.role_title} onChange={(e) => setForm({ ...form, role_title: e.target.value })} placeholder="Backend Developer" /></div>
          <div className="field"><label htmlFor="company">Company (optional)</label><input id="company" value={form.company_name} onChange={(e) => setForm({ ...form, company_name: e.target.value })} placeholder="Company name" /></div>
          <div className="field"><label htmlFor="level">Experience level</label><select id="level" value={form.experience_level} onChange={(e) => setForm({ ...form, experience_level: e.target.value })}><option value="fresher">Fresher</option><option value="entry-level">Entry-level</option><option value="mid-level">Mid-level</option><option value="other">Other</option></select></div>
          <div className="field"><label htmlFor="job">Job description * <span style={{ fontWeight: 400 }}>(minimum 100 characters)</span></label><textarea id="job" required minLength={100} value={form.job_description} onChange={(e) => setForm({ ...form, job_description: e.target.value })} placeholder="Paste the role responsibilities and requirements..." /></div>
          {error && <span className="error">{error}</span>}
          <button className="btn btn-primary" type="submit" disabled={loading}>{loading ? "Saving..." : "Save and continue"}</button>
        </form>
      </section>
    </main>
  );
}

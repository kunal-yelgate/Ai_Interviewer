"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import AppHeader from "@/components/layout/AppHeader";
import { api } from "@/lib/api";

type Workspace = { id: string; role_title: string; company_name: string; experience_level: string; updated_at: string };

export default function DashboardPage() {
  const [workspaces, setWorkspaces] = useState<Workspace[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    api<Workspace[]>("/workspaces").then(setWorkspaces).catch((err) => setError(err.message));
  }, []);

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ paddingTop: 42, paddingBottom: 60 }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "end", marginBottom: 24 }}>
          <div><span className="badge">Workspace</span><h1 style={{ marginBottom: 0 }}>Your preparation</h1></div>
          <Link href="/workspace/new" className="btn btn-primary" style={{ textDecoration: "none" }}>Create workspace</Link>
        </div>
        {error && <p className="error">{error}</p>}
        {workspaces.length === 0 ? (
          <div className="card" style={{ padding: 44, textAlign: "center" }}>
            <h2>Create your first role workspace</h2>
            <p style={{ color: "#667064" }}>Upload a resume and add a job description to get started.</p>
            <Link href="/workspace/new" className="btn btn-primary" style={{ textDecoration: "none", marginTop: 10 }}>Start preparation</Link>
          </div>
        ) : (
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit,minmax(280px,1fr))", gap: 16 }}>
            {workspaces.map((workspace) => (
              <Link key={workspace.id} href={`/workspace/${workspace.id}/resume`} className="card" style={{ padding: 22, color: "#162018", textDecoration: "none" }}>
                <span className="badge">{workspace.experience_level}</span>
                <h2 style={{ marginBottom: 6 }}>{workspace.role_title}</h2>
                <p style={{ color: "#667064" }}>{workspace.company_name || "Company not specified"}</p>
                <strong style={{ fontSize: 13 }}>Open workspace →</strong>
              </Link>
            ))}
          </div>
        )}
      </section>
    </main>
  );
}

"use client";

import Link from "next/link";

export default function AppHeader() {
  return (
    <header style={{ borderBottom: "1px solid #d8d8cf", background: "rgba(247,245,237,.95)" }}>
      <div className="container" style={{ height: 72, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
        <Link href="/dashboard" style={{ color: "#162018", textDecoration: "none", fontWeight: 800, fontSize: 20 }}>
          AI Interviewer
        </Link>
        <nav style={{ display: "flex", gap: 18, alignItems: "center" }}>
          <Link href="/dashboard" style={{ color: "#162018", textDecoration: "none" }}>Dashboard</Link>
          <Link href="/workspace/new" className="btn btn-primary" style={{ textDecoration: "none", padding: "9px 14px" }}>New workspace</Link>
        </nav>
      </div>
    </header>
  );
}

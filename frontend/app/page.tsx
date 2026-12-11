import Link from "next/link";

export default function LandingPage() {
  return (
    <main>
      <nav className="container" style={{ height: 72, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
        <strong style={{ fontSize: 20 }}>AI Interviewer</strong>
        <Link href="/onboarding" className="btn btn-secondary" style={{ textDecoration: "none" }}>Start preparation</Link>
      </nav>
      <section className="container" style={{ minHeight: 620, display: "grid", gridTemplateColumns: "1.1fr .9fr", alignItems: "center", gap: 60 }}>
        <div>
          <span className="badge">Evidence-first preparation</span>
          <h1 style={{ fontSize: 64, lineHeight: 1.03, margin: "22px 0" }}>Prepare for the role you want.</h1>
          <p style={{ fontSize: 20, lineHeight: 1.6, maxWidth: 620, color: "#536052" }}>
            Turn your resume and a target job description into a transparent match estimate, grounded improvements, and realistic interview practice.
          </p>
          <div style={{ display: "flex", gap: 12, marginTop: 30 }}>
            <Link href="/onboarding" className="btn btn-primary" style={{ textDecoration: "none", padding: "15px 22px" }}>Start preparation</Link>
            <Link href="/dashboard" className="btn btn-secondary" style={{ textDecoration: "none", padding: "15px 22px" }}>View dashboard</Link>
          </div>
          <p style={{ marginTop: 24, fontSize: 13, color: "#73786f" }}>Job Match Estimate is an explainable heuristic, not an ATS score. AI feedback can be wrong.</p>
        </div>
        <div className="card" style={{ padding: 24, transform: "rotate(2deg)", boxShadow: "0 24px 60px rgba(31,43,31,.12)" }}>
          <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 20 }}>
            <strong>Role readiness</strong><span className="badge">Estimate</span>
          </div>
          <div style={{ width: 180, height: 180, borderRadius: "50%", margin: "20px auto", display: "grid", placeItems: "center", background: "conic-gradient(#3e6648 0 78%, #e7e8df 78% 100%)" }}>
            <div style={{ width: 130, height: 130, borderRadius: "50%", background: "white", display: "grid", placeItems: "center", fontSize: 38, fontWeight: 800 }}>78</div>
          </div>
          <div style={{ display: "grid", gap: 10 }}>{["Required skills", "Experience alignment", "Project relevance"].map((item) => <div key={item}><div style={{ display: "flex", justifyContent: "space-between", fontSize: 13, marginBottom: 5 }}><span>{item}</span><strong>Strong</strong></div><div className="progress"><div style={{ width: "78%" }} /></div></div>)}</div>
        </div>
      </section>
    </main>
  );
}

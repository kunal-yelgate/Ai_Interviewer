"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

export default function OnboardingPage() {
  const router = useRouter();
  const [name, setName] = useState("");
  const [error, setError] = useState("");

  function continueGuest(event: React.FormEvent) {
    event.preventDefault();
    if (name.trim().length < 2) {
      setError("Enter a name with at least 2 characters.");
      return;
    }
    localStorage.setItem("aii_name", name.trim());
    router.push("/workspace/new");
  }

  return (
    <main className="container" style={{ minHeight: "100vh", display: "grid", placeItems: "center" }}>
      <form onSubmit={continueGuest} className="card" style={{ width: "min(480px, 100%)", padding: 36 }}>
        <span className="badge">Guest workspace</span>
        <h1 style={{ marginBottom: 8 }}>What should we call you?</h1>
        <p style={{ color: "#667064", lineHeight: 1.6 }}>Your name personalises this interface. It is not used to score candidate quality.</p>
        <div className="field" style={{ marginTop: 24 }}>
          <label htmlFor="name">Name</label>
          <input id="name" value={name} onChange={(event) => setName(event.target.value)} placeholder="Your name" autoFocus />
          {error && <span className="error">{error}</span>}
        </div>
        <button className="btn btn-primary" style={{ width: "100%", marginTop: 18 }} type="submit">Continue</button>
        <p style={{ fontSize: 12, color: "#73786f", marginTop: 16 }}>Guest mode keeps work under a browser-specific session. Avoid uploading sensitive data on shared devices.</p>
      </form>
    </main>
  );
}

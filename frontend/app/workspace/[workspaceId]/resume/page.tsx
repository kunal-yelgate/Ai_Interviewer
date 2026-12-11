"use client";

import { useParams } from "next/navigation";
import { useState } from "react";
import Link from "next/link";
import AppHeader from "@/components/layout/AppHeader";
import StepNav from "@/components/layout/StepNav";
import { api } from "@/lib/api";

type Resume = { id: string; extracted_text: string; parsed_resume_json: Record<string, unknown>; parse_status: string };

export default function ResumePage() {
  const { workspaceId } = useParams<{ workspaceId: string }>();
  const [resume, setResume] = useState<Resume | null>(null);
  const [file, setFile] = useState<File | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function upload(event: React.FormEvent) {
    event.preventDefault();
    if (!file) return;
    setLoading(true);
    setError("");
    const form = new FormData();
    form.append("file", file);
    try {
      const result = await api<Resume>(`/workspaces/${workspaceId}/resumes`, { method: "POST", body: form });
      setResume(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Upload failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main>
      <AppHeader />
      <section className="container" style={{ paddingTop: 30, paddingBottom: 60 }}>
        <StepNav workspaceId={workspaceId} active="resume" />
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18, marginTop: 18 }}>
          <form onSubmit={upload} className="card" style={{ padding: 28 }}>
            <span className="badge">Step 1</span>
            <h1>Upload your resume</h1>
            <p style={{ color: "#667064" }}>PDF or DOCX, maximum 10 MB. Scanned PDF OCR is not supported in the MVP.</p>
            <div className="field" style={{ marginTop: 24 }}>
              <label htmlFor="resume">Resume file</label>
              <input id="resume" type="file" accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document" onChange={(e) => setFile(e.target.files?.[0] || null)} />
            </div>
            {error && <p className="error">{error}</p>}
            <button className="btn btn-primary" disabled={!file || loading} style={{ width: "100%", marginTop: 18 }} type="submit">{loading ? "Extracting..." : "Upload and extract"}</button>
          </form>
          <div className="card" style={{ padding: 28, maxHeight: 560, overflow: "auto" }}>
            <h2>Extracted review</h2>
            {!resume ? <p style={{ color: "#667064" }}>Upload a resume to review extracted text and parsed sections.</p> : (
              <>
                {resume.parse_status === "needs_ocr" && <p className="error">This may be a scanned or image-only PDF. OCR is not available. Use a text-based PDF or DOCX.</p>}
                {resume.parse_status === "failed" && <p className="error">Text extraction failed. Try another PDF or DOCX.</p>}
                <pre style={{ whiteSpace: "pre-wrap", fontFamily: "inherit", fontSize: 14, lineHeight: 1.6 }}>{resume.extracted_text || "No text extracted."}</pre>
              </>
            )}
          </div>
        </div>
        {resume && resume.parse_status === "completed" && <div style={{ display: "flex", justifyContent: "flex-end", marginTop: 18 }}><Link href={`/workspace/${workspaceId}/analysis`} className="btn btn-primary" style={{ textDecoration: "none" }}>Review analysis</Link></div>}
      </section>
    </main>
  );
}

import Link from "next/link";

export default function StepNav({ workspaceId, active }: { workspaceId: string; active: string }) {
  const steps = [
    ["resume", "Resume"],
    ["analysis", "Analysis"],
    ["improve", "Improve"],
    ["interview", "Interview"],
  ];
  return (
    <nav className="card" style={{ display: "flex", gap: 4, padding: 6, overflowX: "auto" }}>
      {steps.map(([key, label]) => (
        <Link key={key} href={`/workspace/${workspaceId}/${key}`} style={{
          flex: 1, minWidth: 110, textAlign: "center", textDecoration: "none", color: "#162018",
          borderRadius: 10, padding: "10px 8px", background: active === key ? "#dbe7d4" : "transparent", fontWeight: 700,
        }}>{label}</Link>
      ))}
    </nav>
  );
}

import { useState } from "react";
import { createRoot } from "react-dom/client";

const API = "http://localhost:8000";

function App() {
  const [names, setNames] = useState("");
  const [draw, setDraw] = useState(null);
  const [error, setError] = useState("");
  const [code, setCode] = useState("");
  const [match, setMatch] = useState(null);

  async function start() {
    setError("");
    const list = names.split(",").map((n) => n.trim()).filter(Boolean);
    const res = await fetch(`${API}/draws`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ names: list }),
    });
    const body = await res.json();
    if (!res.ok) return setError(body.detail);
    setDraw(body);
  }

  async function lookUp() {
    const res = await fetch(`${API}/draws/${draw.draw_id}/me?code=${encodeURIComponent(code)}`);
    const body = await res.json();
    setMatch(res.ok ? body : null);
    if (!res.ok) setError(body.detail);
  }

  return (
    <main>
      <h1>Secret Santa</h1>
      <label>Names, comma separated <input aria-label="names" value={names} onChange={(e) => setNames(e.target.value)} /></label>
      <button onClick={start}>Draw</button>
      {error && <p role="alert">{error}</p>}
      {draw && (
        <section>
          <h2>Personal codes</h2>
          <ul>{Object.entries(draw.codes).map(([n, c]) => <li key={n}>{n}: <code data-testid={`code-${n}`}>{c}</code></li>)}</ul>
          <label>Your code <input aria-label="code" value={code} onChange={(e) => setCode(e.target.value)} /></label>
          <button onClick={lookUp}>Show my match</button>
          {match && <p data-testid="match">{match.name}, you give a gift to {match.gives_to}</p>}
        </section>
      )}
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);

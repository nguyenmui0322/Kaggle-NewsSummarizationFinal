import React, { useState } from "react";
import "./App.css";

function App() {
  const [url, setUrl] = useState("");
  const [transcript, setTranscript] = useState("");
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setTranscript("");
    setSummary("");
    setError("");
    setLoading(true);
    try {
      const res = await fetch("http://127.0.0.1:8000/get-transcript", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Có lỗi xảy ra");
      setTranscript(data.transcript);
      setSummary(data.summary);
    } catch (err: any) {
      setError(err.message || "Có lỗi xảy ra");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h2>YouTube Tool</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Paste YouTube link..."
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          style={{ width: "60%", padding: 8, fontSize: 16 }}
          required
        />
        <button
          type="submit"
          style={{ marginLeft: 12, padding: 8, fontSize: 16, marginTop: 4 }}
          disabled={loading}
        >
          {loading ? "Đang xử lý..." : "Lấy transcript & tóm tắt"}
        </button>
      </form>
      {error && <div style={{ color: "red", marginTop: 16 }}>{error}</div>}
      {summary && (
        <div style={{ marginTop: 24 }}>
          <h3>Tóm tắt:</h3>
          <div
            style={{
              whiteSpace: "pre-wrap",
              background: "#e3f2fd",
              padding: 16,
              borderRadius: 8,
              border: "1px solid #2196f3",
            }}
          >
            {summary}
          </div>
        </div>
      )}
      {transcript && (
        <div style={{ marginTop: 24 }}>
          <h3>Transcript:</h3>
          <div
            style={{
              whiteSpace: "pre-wrap",
              background: "#f7f7f7",
              padding: 16,
              borderRadius: 8,
              maxHeight: 400,
              overflowY: "auto",
            }}
          >
            {transcript}
          </div>
        </div>
      )}
    </div>
  );
}

export default App;

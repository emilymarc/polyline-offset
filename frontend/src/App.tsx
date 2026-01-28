import { useState } from "react";
import { StationOffsetForm } from "./components/Form";
import { ResultView } from "./components/ResultView";
import type { StationOffsetResponse } from "./api/stationOffset";

function App() {
  const [result, setResult] = useState<StationOffsetResponse | null>(null);
  const [error, setError] = useState<string>("");

  return (
    <div style={{ padding: "2rem", fontFamily: "sans-serif", maxWidth: 720 }}>
      <h1>Station &amp; Offset Calculator</h1>

      <StationOffsetForm
        onResult={(r) => {
          setError("");
          setResult(r);
        }}
        onError={(msg) => {
          if (msg) setError(msg);
          setResult(null);
        }}
      />

      {error && (
        <div style={{ marginTop: "1rem", color: "crimson" }}>
          <strong>Error:</strong> {error}
        </div>
      )}

      {result && <ResultView result={result} />}
    </div>
  );
}

export default App;

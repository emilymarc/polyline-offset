import { useMemo, useState } from "react";
import { computeStationOffset } from "../api/stationOffset";
import type {StationOffsetResponse } from "../api/stationOffset";

export function StationOffsetForm(props: {
  onResult: (r: StationOffsetResponse) => void;
  onError: (msg: string) => void;
}) {
  const [file, setFile] = useState<File | null>(null);
  const [x, setX] = useState("7");
  const [y, setY] = useState("4");
  const [loading, setLoading] = useState(false);

  const canSubmit = useMemo(() => {
    if (!file) return false;
    if (x.trim() === "" || y.trim() === "") return false;
    if (Number.isNaN(Number(x)) || Number.isNaN(Number(y))) return false;
    return true;
  }, [file, x, y]);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    props.onError("");
    setLoading(true);
    try {
      if (!file) throw new Error("Please select a CSV file.");

      const result = await computeStationOffset({
        file,
        pointX: parseFloat(x.replace(",", ".")),
        pointY: parseFloat(y.replace(",", ".")),

      });

      props.onResult(result);
    } catch (err) {
      props.onError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} style={{ display: "grid", gap: "1rem" }}>
      <label style={{ display: "grid", gap: ".5rem" }}>
        <span>Polyline CSV</span>
        <input
          type="file"
          accept=".csv,text/csv"
          onChange={(e) => setFile(e.target.files?.[0] ?? null)}
        />
      </label>

      <div style={{ display: "flex", gap: "1rem" }}>
        <label style={{ display: "grid", gap: ".5rem", flex: 1 }}>
          <span>Point X</span>
          <input value={x} onChange={(e) => setX(e.target.value)} inputMode="numeric" />
        </label>

        <label style={{ display: "grid", gap: ".5rem", flex: 1 }}>
          <span>Point Y</span>
          <input value={y} onChange={(e) => setY(e.target.value)} inputMode="numeric" />
        </label>
      </div>

      <button type="submit" disabled={!canSubmit || loading}>
        {loading ? "Computing..." : "Compute"}
      </button>
    </form>
  );
}

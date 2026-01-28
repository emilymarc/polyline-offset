import type { StationOffsetResponse } from "../api/stationOffset";
import { formatDecimal } from "../utils/formatting";

export function ResultView({ result }: { result: StationOffsetResponse }) {
  return (
    <div style={{ marginTop: "1rem" }}>
      <h2>Result</h2>
      <ul>
        <li>Station: {formatDecimal(result.station)}</li>
        <li>Offset: {formatDecimal(result.offset)}</li>
        <li>
          Closest point: ({formatDecimal(result.closest_point.x)}, {formatDecimal(result.closest_point.y)})
        </li>
        {typeof result.segment_index === "number" && (
          <li>Segment index: {result.segment_index}</li>
        )}
      </ul>
    </div>
  );
}

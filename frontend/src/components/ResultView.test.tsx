import { render, screen } from "@testing-library/react";
import { ResultView } from "./ResultView";
import type { StationOffsetResponse } from "../api/stationOffset";

test("renders station/offset and closest point", () => {
  const result: StationOffsetResponse = {
    station: 14,
    offset: 2,
    closest_point: { x: 10, y: 4 },
    segment_index: 1,
  };

  render(<ResultView result={result} />);

  expect(screen.getByText(/Station:/)).toHaveTextContent(/Station:\s*14([.,]00)?/);
  expect(screen.getByText(/Offset:/)).toHaveTextContent(/Offset:\s*2([.,]00)?/);
  expect(screen.getByText(/Closest point:/)).toHaveTextContent(/Closest point:\s*\(10[.,]00,\s*4[.,]00\)/);
  expect(screen.getByText(/Segment index:/)).toHaveTextContent("Segment index: 1");
});

export type StationOffsetResponse = {
  station: number;
  offset: number;
  closest_point: { x: number; y: number };
  segment_index?: number;
};

export async function computeStationOffset(params: {
  file: File;
  pointX: number;
  pointY: number;
}): Promise<StationOffsetResponse> {
  const form = new FormData();
  form.append("file", params.file);
  form.append("point_x", String(params.pointX));
  form.append("point_y", String(params.pointY));

  const resp = await fetch("/api/station-offset/", {
    method: "POST",
    body: form,
  });

  const data = await resp.json();

  if (!resp.ok) {
    const msg =
      (data?.error as string | undefined) ??
      (data?.detail as string | undefined) ??
      JSON.stringify(data);
    throw new Error(msg);
  }

  return data as StationOffsetResponse;
}

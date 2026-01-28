from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Tuple
import math

from stationing.domain.models import Point


@dataclass(frozen=True)
class StationOffsetResult:
    station: float
    offset: float
    closest_point: Point
    segment_index: int  # útil para debug/testes


def _distance(a: Point, b: Point) -> float:
    # Distância euclidiana entre dois pontos
    return math.hypot(b.x - a.x, b.y - a.y)


def _closest_point_on_segment(a: Point, b: Point, p: Point) -> tuple[Point, float]:
    """
    Retorna:
      - o ponto C mais próximo de P no segmento AB
      - t_clamped (posição relativa no segmento: 0 = A, 1 = B)
    """
    abx, aby = (b.x - a.x), (b.y - a.y)
    apx, apy = (p.x - a.x), (p.y - a.y)

    ab_dot_ab = abx * abx + aby * aby
    if ab_dot_ab == 0:
        # Segmento degenerado: A == B
        return a, 0.0

    ap_dot_ab = apx * abx + apy * aby
    t = ap_dot_ab / ab_dot_ab

    # clamp para garantir que o ponto fique no segmento
    t_clamped = max(0.0, min(1.0, t))

    cx = a.x + t_clamped * abx
    cy = a.y + t_clamped * aby
    return Point(cx, cy), t_clamped


class StationOffsetService:
    """
    Serviço de domínio: calcula Station e Offset de um ponto em relação a uma polilinha.
    """

    def compute(self, polyline: List[Point], point: Point) -> StationOffsetResult:
        if len(polyline) < 2:
            raise ValueError("Polyline must have at least 2 points")

        best_offset = float("inf")
        best_station = 0.0
        best_closest = polyline[0]
        best_seg_idx = 0

        # soma acumulada dos comprimentos dos segmentos anteriores
        station_accum = 0.0

        for i in range(len(polyline) - 1):
            a = polyline[i]
            b = polyline[i + 1]

            seg_len = _distance(a, b)
            closest, t_clamped = _closest_point_on_segment(a, b, point)

            offset = _distance(point, closest)

            # Se esse segmento é melhor, atualiza o "melhor resultado"
            if offset < best_offset:
                best_offset = offset
                best_closest = closest
                best_seg_idx = i

                # Station = tudo antes + fração dentro do segmento atual
                best_station = station_accum + (t_clamped * seg_len)

            station_accum += seg_len

        return StationOffsetResult(
            station=best_station,
            offset=best_offset,
            closest_point=best_closest,
            segment_index=best_seg_idx,
        )

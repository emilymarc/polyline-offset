from __future__ import annotations

import csv
#from dataclasses import dataclass
from dataclasses import dataclass
from io import TextIOWrapper
from typing import IO, Iterable, List, Tuple


@dataclass
class Point:
    x: float
    y: float


class PolylineParseError(ValueError):
    """Erro de parsing/validação do arquivo de polilinha."""


def _iter_csv_rows(text_csv: IO[str]) -> Iterable[tuple[int, list[str]]]:
    """
    Itera linhas do CSV -> retorna (nº linha, valor linha).
    """
    reader = csv.reader(text_csv)
    for line_num, row in enumerate(reader, start=1):
        yield line_num, row


def _format_point(row: list[str], line_num: int) -> Point:
    """
    Converte uma linha CSV em Point ( , ).
    - mínimo 2 colunas: x,y
    """
    if len(row) < 2:
        raise PolylineParseError(f"Line {line_num}: expected 2 columns 'x,y', got {row!r}")

    raw_x, raw_y = row[0].strip(), row[1].strip()

    if raw_x == "" or raw_y == "":
        raise PolylineParseError(f"Line {line_num}: empty coordinate value in {row!r}")

    try:
        x = float(raw_x)
        y = float(raw_y)
    except ValueError as exc:
        raise PolylineParseError(f"Line {line_num}: non-numeric coordinate in {row!r}") from exc

    return Point(x=x, y=y)


def read_polyline_csv(uploaded_file) -> List[Tuple[float, float]]:
    """
    Lê arquivo CSV (sem header) com formato: x,y por linha.
    Retorna lista de pontos (x, y) como float.
    """
    if uploaded_file is None:
        raise PolylineParseError("File is required")

    filename = getattr(uploaded_file, "name", "") or ""
    if filename and not filename.lower().endswith(".csv"):
        raise PolylineParseError("Invalid file type: expected a .csv file")

    # Django/DRF entrega arquivo binário; convertemos para texto
    # newline="" é recomendado pelo módulo csv
    try:
        text_csv = TextIOWrapper(uploaded_file.file, encoding="utf-8", newline="")
    except Exception as exc:
        raise PolylineParseError("Could not open uploaded file as text") from exc


    points: list[Point] = []
    for line_num, row in _iter_csv_rows(text_csv): 
        if not row:
            continue

        points.append(_format_point(row=row, line_num=line_num))

    if len(points) < 2:
        raise PolylineParseError("Polyline must have at least 2 points")

    # Mantém assinatura original (List[Tuple[float,float]])
    return [(p.x, p.y) for p in points]

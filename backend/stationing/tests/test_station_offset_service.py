import pytest
from stationing.domain.models import Point
from stationing.services.station_offset_service import StationOffsetService
import io
from django.urls import reverse
from rest_framework.test import APIClient

def test_station_offset_endpoint_accepts_file_and_point():
    client = APIClient()
    url = reverse("station-offset") # reverse uses complete url

    csv_content = "0,0\n10,0\n10,10\n" # (0,0),(10,0),(10,10)
    file_obj = io.BytesIO(csv_content.encode("utf-8")) # binary
    file_obj.name = "polyline.csv" 

    response = client.post(
        url,
        data={"file": file_obj, "point_x": 12, "point_y": 4}, #input
        format="multipart",
    )

    assert response.status_code == 200 # check if 200
    data = response.json()
    assert "station" in data
    assert "offset" in data
    assert "closest_point" in data

def test_point_projects_before_segment_clamps_to_a():
    polyline = [Point(0, 0), Point(10, 0)]
    p = Point(-5, 2)

    result = StationOffsetService().compute(polyline, p)

    # Projeção cai antes: ponto mais próximo é A(0,0)
    assert result.closest_point == Point(0.0, 0.0)
    assert result.station == 0.0
    assert result.offset == pytest.approx(((-5)**2 + 2**2) ** 0.5)

def test_point_projects_after_segment_clamps_to_b():
    polyline = [Point(0, 0), Point(10, 0)]
    p = Point(15, 6)

    result = StationOffsetService().compute(polyline, p)

    # Projeção cai depois: ponto mais próximo é B(10,0)
    assert result.closest_point == Point(10.0, 0.0)
    assert result.station == 10.0
    assert result.offset == pytest.approx(((5)**2 + 6**2) ** 0.5)

def test_station_accumulates_across_segments():
    polyline = [Point(0, 0), Point(10, 0), Point(10, 10)]
    p = Point(12, 4)

    result = StationOffsetService().compute(polyline, p)

    assert result.segment_index == 1
    assert result.closest_point == Point(10.0, 4.0)
    assert result.offset == 2.0
    assert result.station == 14.0

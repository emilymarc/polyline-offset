from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import StationOffsetRequestSerializer
from stationing.infrastructure.csv_read import read_polyline_csv, PolylineParseError

from stationing.domain.models import Point
from stationing.services.station_offset_service import StationOffsetService


class StationOffsetView(APIView):
    def post(self, request):
        serializer = StationOffsetRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            polyline = read_polyline_csv(serializer.validated_data["file"])
        except PolylineParseError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        # Converte infra -> domínio
        polyline_points = [Point(x, y) for (x, y) in polyline]

        p = Point(
            float(serializer.validated_data["point_x"]),
            float(serializer.validated_data["point_y"]),
        )

        result = StationOffsetService().compute(polyline_points, p)

        return Response(
            {
                "station": result.station,
                "offset": result.offset,
                "closest_point": {"x": result.closest_point.x, "y": result.closest_point.y},
                "segment_index": result.segment_index,
            },
            status=status.HTTP_200_OK,
        )


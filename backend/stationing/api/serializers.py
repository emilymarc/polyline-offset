from rest_framework import serializers

class StationOffsetRequestSerializer(serializers.Serializer):
    file = serializers.FileField()
    point_x = serializers.FloatField()
    point_y = serializers.FloatField()


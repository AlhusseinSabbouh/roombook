from django.shortcuts import get_object_or_404
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.rooms import services
from apps.rooms.models import Room
from apps.rooms.serializers import RepairSerializer, RoomSerializer


class HoursView(APIView):
    def get(self, request):
        opens, closes = services.OPENS, services.CLOSES
        return Response({"opens": f"{opens:%H:%M}", "closes": f"{closes:%H:%M}"})


class RoomListView(ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer


class StartRepairView(APIView):
    def post(self, request, room_id):
        room = get_object_or_404(Room, id=room_id)
        serializer = RepairSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        room = services.start_repair(room, serializer.validated_data["note"])
        return Response(RoomSerializer(room).data)


class FinishRepairView(APIView):
    def post(self, request, room_id):
        room = get_object_or_404(Room, id=room_id)
        return Response(RoomSerializer(services.finish_repair(room)).data)

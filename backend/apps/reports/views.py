from rest_framework.response import Response
from rest_framework.views import APIView

from apps.bookings.serializers import DaySerializer
from apps.reports import services


class DayReportView(APIView):
    def get(self, request):
        day = DaySerializer(data=request.query_params)
        day.is_valid(raise_exception=True)
        return Response(services.day_report(day.validated_data["date"]))


class WeekReportView(APIView):
    def get(self, request):
        day = DaySerializer(data=request.query_params)
        day.is_valid(raise_exception=True)
        return Response(services.week_report(day.validated_data["date"]))

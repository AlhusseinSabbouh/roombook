from django.urls import path

from apps.reports import views

urlpatterns = [
    path("day/", views.DayReportView.as_view()),
    path("week/", views.WeekReportView.as_view()),
]

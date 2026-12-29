from django.urls import path

from apps.rooms import views

urlpatterns = [
    path("", views.RoomListView.as_view()),
    path("hours/", views.HoursView.as_view()),
    path("<int:room_id>/start-repair/", views.StartRepairView.as_view()),
    path("<int:room_id>/finish-repair/", views.FinishRepairView.as_view()),
]

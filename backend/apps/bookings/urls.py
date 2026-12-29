from django.urls import path

from apps.bookings import views

urlpatterns = [
    path("", views.BookingListView.as_view()),
]

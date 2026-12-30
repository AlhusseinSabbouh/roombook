from django.urls import path

from apps.bookings import views

urlpatterns = [
    path("", views.BookingListView.as_view()),
    path("mine/", views.MyBookingsView.as_view()),
    path("<int:booking_id>/rename/", views.RenameView.as_view()),
]

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/accounts/", include("apps.accounts.urls")),
    path("api/rooms/", include("apps.rooms.urls")),
    path("api/bookings/", include("apps.bookings.urls")),
    path("api/reports/", include("apps.reports.urls")),
]

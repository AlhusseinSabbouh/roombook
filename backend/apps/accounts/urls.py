from django.urls import path

from apps.accounts import views

urlpatterns = [
    path("sign-in/", views.SignInView.as_view()),
    path("me/", views.MeView.as_view()),
]

from django.urls import path

from . import views

app_name = "portal"

urlpatterns = [
    path("", views.home, name="home"),
    path("mess/<int:mess_id>/", views.mess_detail, name="detail"),
    path("mess/<int:mess_id>/rate/", views.submit_rating, name="rate"),
]

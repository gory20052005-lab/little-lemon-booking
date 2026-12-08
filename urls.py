from django.contrib import admin
from django.urls import path
from restaurant import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("book/", views.book, name="book"),
    path("reservations/", views.reservations, name="reservations"),
    path("bookings", views.bookings, name="bookings"),
    path("bookings/", views.bookings, name="bookings_slash"),
]

import json
from datetime import datetime
from django.core import serializers
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie
from .models import Booking


@ensure_csrf_cookie
def book(request):
    return render(request, "book.html")


def reservations(request):
    all_bookings = Booking.objects.all().order_by("reservation_date", "reservation_slot")
    data = serializers.serialize("json", all_bookings)
    return HttpResponse(data, content_type="application/json")


@csrf_exempt
def bookings(request):
    if request.method == "POST":
        try:
            body = json.loads(request.body.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            body = {}

        first_name = (body.get("first_name") or request.POST.get("first_name") or "Guest").strip()
        reservation_date_str = (
            body.get("reservation_date") or request.POST.get("reservation_date") or ""
        ).strip()
        raw_slot = body.get("reservation_slot")
        if raw_slot is None or raw_slot == "":
            raw_slot = request.POST.get("reservation_slot") or 10

        try:
            if reservation_date_str:
                parsed_date = datetime.strptime(reservation_date_str[:10], "%Y-%m-%d").date()
            else:
                parsed_date = datetime.today().date()
        except ValueError:
            parsed_date = datetime.today().date()

        try:
            slot_int = int(raw_slot)
        except (ValueError, TypeError):
            slot_int = 10

        booking = Booking.objects.create(
            first_name=first_name,
            reservation_date=parsed_date,
            reservation_slot=slot_int,
        )
        data = serializers.serialize("json", [booking])
        return HttpResponse(data, content_type="application/json", status=201)

    date_param = request.GET.get("date")
    if date_param:
        try:
            parsed_date = datetime.strptime(date_param[:10], "%Y-%m-%d").date()
            queryset = Booking.objects.filter(reservation_date=parsed_date).order_by("reservation_slot")
        except ValueError:
            queryset = Booking.objects.none()
    else:
        queryset = Booking.objects.all().order_by("reservation_date", "reservation_slot")

    data = serializers.serialize("json", queryset)
    return HttpResponse(data, content_type="application/json")
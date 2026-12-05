from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm
from .models import Parcel
from django.utils import timezone


def landing(request):
    if request.user.is_authenticated:
        return redirect('home')
    return redirect('login')


@login_required
def home(request):
    return render(request, 'calc/home.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'calc/register.html', {'form': form})


@login_required
def parcels(request):
    return render(request, 'calc/parcels.html')


@login_required
def about(request):
    return render(request, 'calc/about.html')


@login_required
def contacts(request):
    return render(request, 'calc/contacts.html')

@login_required(login_url="/")
def dashboard(request):
    bookings = (Booking.objects.filter(user=request.user)
                .select_related("trip").order_by("-trip__travel_date"))
    parcels = Parcel.objects.filter(sender=request.user).order_by("-created")
    return render(request, "calc/dashboard.html", {"bookings": bookings, "parcels": parcels, "today": timezone.localdate()})


from django.shortcuts import render
from django.utils.dateparse import parse_date
from .models import Trip, TOWNS

def home(request):
    origin = request.GET.get("origin", "")
    destination = request.GET.get("destination", "")
    date = request.GET.get("date", "")
    trips = None

    if origin and destination and date:
        try:
            day = parse_date(date)
        except ValueError:
            day = None
        trips = Trip.objects.filter(
            origin=origin, destination=destination, travel_date=day
        ).order_by("departure_time") if day else []

    return render(request, "calc/home.html", {
        "towns": [t for t, _ in TOWNS],
        "origin": origin, "destination": destination,
        "date": date, "trips": trips,
    })

    from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Trip, Booking

@login_required(login_url="/")
def book_seat(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id, travel_date__gte=timezone.localdate())
    error = booked = None

    if request.method == "POST":
        seat = request.POST.get("seat", "")
        valid = [str(n) for n in range(1, trip.total_seats + 1)]
        if seat in valid:
            try:
                with transaction.atomic():
                    booked = Booking.objects.create(trip=trip, user=request.user, seat_number=int(seat))
            except IntegrityError:
                error = "That seat has just been taken. Please choose another."
        else:
            error = "Please choose a seat."

    taken = set(Booking.objects.filter(trip=trip).values_list("seat_number", flat=True))
    front = max(trip.total_seats - 5, 0)
    back_row = (front + 3) // 4 + 1
    seats = []
    for n in range(1, trip.total_seats + 1):
        if n <= front:
            row = (n - 1) // 4 + 1
            col = [1, 2, 4, 5][(n - 1) % 4]
        else:
            row = back_row
            col = n - front
        seats.append({"number": n, "row": row, "col": col, "taken": n in taken})

    return render(request, "calc/book.html", {
        "trip": trip, "seats": seats, "error": error, "booked": booked,
        "full": len(taken) >= trip.total_seats,
    })
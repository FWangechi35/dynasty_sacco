from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.user.username} ({self.phone})"

# Create your models here.



TOWNS = [(t, t) for t in ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret", "Thika", "Nyeri", "Meru"]]

class Trip(models.Model):
    origin = models.CharField(max_length=50, choices=TOWNS)
    destination = models.CharField(max_length=50, choices=TOWNS)
    travel_date = models.DateField()
    departure_time = models.TimeField()
    bus_number = models.CharField(max_length=20)
    fare = models.PositiveIntegerField()
    total_seats = models.PositiveIntegerField(default=33)

    def __str__(self):
        return f"{self.origin} to {self.destination} on {self.travel_date}"

class Booking(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    seat_number = models.PositiveIntegerField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["trip", "seat_number"], name="one_booking_per_seat")
        ]

    def __str__(self):
        return f"{self.user} - seat {self.seat_number} - {self.trip}"

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["trip", "seat_number"], name="one_booking_per_seat")
        ]

    def __str__(self):
        return f"{self.user} - seat {self.seat_number} - {self.trip}"
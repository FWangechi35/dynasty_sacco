from django.contrib import admin



# Register your models here.
from .models import Trip

admin.site.register(Trip)

from .models import Booking
admin.site.register(Booking)

from .models import Parcel
admin.site.register(Parcel)
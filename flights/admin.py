from django.contrib import admin
from .models import Flight, Airport, Passenger

# Register your models here.
class FlightAmin(admin.ModelAdmin):
    list_display = ("id", "origin", "destination", "duration")

admin.site.register(Flight, FlightAmin)
admin.site.register(Airport)
admin.site.register(Passenger)

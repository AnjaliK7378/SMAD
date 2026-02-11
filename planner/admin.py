from django.contrib import admin
from planner.models import Profile, Trip # Added Profile here

admin.site.register(Profile)
admin.site.register(Trip)
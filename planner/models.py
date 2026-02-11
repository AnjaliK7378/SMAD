from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    interest = models.CharField(max_length=50)
    budget = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.user.username}'s Profile"

class Trip(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE) # Connects trip to the traveler
    source = models.CharField(max_length=100) # Where they are coming from
    destination = models.CharField(max_length=100) # Where they are going
    travel_date = models.DateField() # When they are traveling
    status = models.CharField(max_length=50, default="Confirmed") # To track synchronization status

    def __str__(self):
        return f"{self.user.username} to {self.destination}"
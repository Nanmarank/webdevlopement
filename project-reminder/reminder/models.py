from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.username
    

class Profile(models.Model):
    # Make user field nullable temporarily for migration
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile", null=True, blank=True)
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=20, choices=[
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
        ('Prefer not to say', 'Prefer not to say'),
    ])
    medical_history = models.TextField(blank=True)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    

class Medicine(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='medicines')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    # ⏰ store only time of day (not full date)
    reminder_time_1 = models.TimeField(null=True, blank=True)
    reminder_time_2 = models.TimeField(null=True, blank=True)
    reminder_time_3 = models.TimeField(null=True, blank=True)
    email = models.EmailField(blank=True, null=True) 

    def __str__(self):
        return f"{self.name} ({self.profile.name})"
    





    
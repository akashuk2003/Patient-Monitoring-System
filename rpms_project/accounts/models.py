from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('PT', 'Patient'),
        ('DR', 'Doctor'),
    ]
    role = models.CharField(max_length=2, choices=ROLE_CHOICES, default='PT')

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    age = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.user.username
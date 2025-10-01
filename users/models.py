from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    ROLES_CHOICES = (
        ('manager', 'manager'),
        ('supervisor', 'supervisor'),
        ('staff', 'staff'),
        ('client', 'client'),
    )
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=100, choices=ROLES_CHOICES, default='client')
    
    def __str__(self):
        return f"{self.username} ({self.role})"

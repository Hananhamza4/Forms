from django.db import models
from django.contrib.auth.models import User


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name


class Login(models.Model):
    email = models.EmailField()
    password = models.CharField(max_length=128)  # added max_length

    def __str__(self):
        return self.email   


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # renamed from username → user
    mobile = models.CharField(max_length=15)

    def __str__(self):
        return self.user.username

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin, AbstractUser
from django.utils import timezone
from mutagen.mp3 import MP3
from datetime import timedelta

# Create your models here.


class CustomUserManager(BaseUserManager):
    def _create_user(self, username, phonenumber=None, firstname=None, lastname=None, password=None, profile_picture=None, role=None, **extra_fields):
        if not username:
            raise ValueError('The Username field must be set')
        user = self.model(
            username=username,
            phonenumber=phonenumber,
            firstname=firstname,
            lastname=lastname,
            profile_picture=profile_picture,
            role=role,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, username=None, phonenumber=None, firstname=None, lastname=None, password=None, profile_picture=None, role='admin', **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self._create_user(
            username=username,
            phonenumber=phonenumber,
            firstname=firstname,
            lastname=lastname,
            password=password,
            profile_picture=profile_picture,
            role=role,
            **extra_fields
        )
    
    def create_viewer(self, username=None, phonenumber=None, firstname=None, lastname=None, password=None, profile_picture=None, role='viewer', **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(
            username=username,
            phonenumber=phonenumber,
            firstname=firstname,
            lastname=lastname,
            password=password,
            profile_picture=profile_picture,
            role=role,
            **extra_fields
        )
    
    def create_artist(self, username=None, phonenumber=None, firstname=None, lastname=None, password=None, profile_picture=None, role='artist', **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(
            username=username,
            phonenumber=phonenumber,
            firstname=firstname,
            lastname=lastname,
            password=password,
            profile_picture=profile_picture,
            role=role,
            **extra_fields
        )

class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('viewer', 'Viewer'),
        ('artist', 'Artist'),
        ('admin', 'Admin'),
    )
    phonenumber = models.CharField(max_length=14, blank=True, null=True)
    username = models.CharField(max_length=20, blank=False, null=False, unique=True)
    password = models.CharField(max_length=20, blank=False, null=False)
    firstname = models.CharField(max_length=20, null=True, blank=True)
    lastname = models.CharField(max_length=20, null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='viewer')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username
    
    def get_fullname(self):
        return f"{self.firstname} {self.lastname}"
    
class Music(models.Model):
    artist = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, limit_choices_to={'role': 'artist'})
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='songs/')
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)

    duration = models.DurationField(blank=True, null=True)

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)  # save file first
        try:
            if self.file and not self.duration:
                audio = MP3(self.file.path)
                self.duration = timedelta(seconds=int(audio.info.length))
                super().save(update_fields=['duration'])
        except Exception:
            pass
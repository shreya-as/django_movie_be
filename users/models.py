from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission

# Create your models here.
# By default, Django uses username as the login field.
# But in modern apps, users usually log in with email.

class User(AbstractUser):
    email=models.EmailField(unique=True)
       # Override reverse relation names to avoid clashes
    groups = models.ManyToManyField(
        Group,
        related_name='custom_user_set',  # change from default 'user_set'
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='custom_user_permissions_set',  # change from default 'user_set'
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )
    USERNAME_FILED='email' #login with email instead of username
    REQUIRED_FILEDS=['username'] #still require username for display

    def __str__(self):
        return self.email
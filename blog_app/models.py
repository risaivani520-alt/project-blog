from django.db import models
from django.utils import timezone

class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class Meta:
    db_table='user'

def __str__(self):
    return self.name

class Post(models.Model):
    title=models.CharField(max_length=100)
    content=models.TextField(max_length=200)
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    date=models.DateTimeField(default=timezone.now())
    

class Meta:
    db_table='post'

def __str__(self):
    return self.title


class Profile(models.Model):
    name=models.CharField(max_length=100)
    user_profile=models.ForeignKey(User,on_delete=models.CASCADE)
    bio=models.TextField(max_length=200)
    image=models.ImageField(upload_to='image/')

class Meta:
    db_table='profile'

def __str__(self):
    return self.name

 # Create your models here.

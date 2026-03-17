from django.db import models
from django.utils import timezone
# Create your models here.

class userinfo(models.Model):
    username=models.CharField(max_length=100,unique=True)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)
    is_deleted=models.BooleanField(default=False)
    class Meta:
        db_table='userinfo'
        
    def __str__(self):
        return self.username


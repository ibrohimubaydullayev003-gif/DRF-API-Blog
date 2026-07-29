from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid



class User(AbstractUser):

    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    phone_number = models.CharField(max_length=13,blank=True,null=True)
    
    followers = models.ManyToManyField("self",symmetrical=False, related_name="following", blank=True)

    def __str__(self):

        return self.username
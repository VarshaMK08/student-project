from django.db import models

# Create your models here.

class Events(models.Model):
    event_id = models.AutoField(primary_key=True)
    name= models.CharField(max_length=100)
    desc = models.CharField(max_length=1000)
    price = models.FloatField()
    limit = models.IntegerField()

class Hosts(models.Model):
    host_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=500)
    image = models.TextField()

class EventHost(models.Model):
    event_host_id = models.AutoField(primary_key=True)
    event_id = models.ForeignKey(Events,on_delete=models.CASCADE)
    host_id = models.ForeignKey(Hosts,on_delete=models.CASCADE)

class Registration(models.Model):
    reg_id = models.AutoField(primary_key=True)
    email = models.EmailField()
    phone = models.CharField()
    event_id = models.ForeignKey(Events,on_delete=models.CASCADE)

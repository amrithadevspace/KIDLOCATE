from django.db import models

# Create your models here.


class Police(models.Model):
    police_id = models.AutoField(primary_key=True)
    status = models.CharField(max_length=45)
    station_name = models.CharField(max_length=45)
    stationid_no = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    city = models.CharField(max_length=45)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    address = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'police'


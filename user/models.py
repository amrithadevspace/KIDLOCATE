from django.db import models

# Create your models here.


class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)
    date_of_birth = models.DateField()
    email_id = models.CharField(max_length=45)
    phone_no = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'user'


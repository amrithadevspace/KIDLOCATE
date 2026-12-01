from django.db import models

# Create your models here.


class Missing(models.Model):
    missing_id = models.AutoField(primary_key=True)
    status = models.CharField(max_length=45)
    date = models.DateField()
    missing_name = models.CharField(max_length=45)
    age = models.CharField(max_length=45)
    photo = models.CharField(max_length=100)
    missing_date = models.DateField()
    missing_place = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    dress_discription = models.CharField(max_length=45)
    physical = models.CharField(max_length=45)
    guardian_name = models.CharField(max_length=45)
    contact_no = models.CharField(max_length=45)
    address = models.CharField(max_length=50)
    gender=models.CharField(max_length=50)
    discription = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'missing'


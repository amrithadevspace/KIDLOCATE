from django.db import models

# Create your models here.

class EmergencyNo(models.Model):
    emergency_id = models.AutoField(primary_key=True)
    service = models.CharField(max_length=45)
    emergency_no = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'emergency_no'

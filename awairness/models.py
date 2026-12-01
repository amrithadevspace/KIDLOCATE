from django.db import models
from police.models import Police
# Create your models here.
class Awairness(models.Model):
    awairness_id = models.AutoField(primary_key=True)
    # police_id = models.CharField(max_length=45)
    police = models.ForeignKey(Police, on_delete=models.CASCADE)
    date = models.DateField()
    awairness = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'awairness'

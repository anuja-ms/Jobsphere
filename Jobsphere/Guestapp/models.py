from django.db import models


# Create your models here.
class tbl_login(models.Model):
    loginid = models.AutoField(primary_key=True)
    username = models.CharField(max_length=25)
    password = models.CharField(max_length=25)
    role = models.CharField(max_length=25)
    status = models.CharField(max_length=25)

from Adminapp.models import tbl_location

class tbl_registration(models.Model):
      companyid = models.AutoField(primary_key=True)
      companyname = models.CharField(max_length=25)
      email=models.CharField(max_length=50)
      phone=models.BigIntegerField()
      logo=models.ImageField()
      idproof=models.ImageField(default=0)
      loginid=models.ForeignKey(tbl_login,on_delete=models.CASCADE)
      locationid=models.ForeignKey(tbl_location,on_delete=models.CASCADE)
      description=models.CharField(max_length=500)
      


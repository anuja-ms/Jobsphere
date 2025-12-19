from django.db import models

# Create your models here.

from Guestapp.models import tbl_registration

class tbl_jobpost(models.Model):
    jobid = models.AutoField(primary_key=True)
    requirment = models.CharField(max_length=400)
    cutoff=models.IntegerField(max_length=25)
    postdate=models.DateField(auto_now_add=True)
    applicationend=models.DateField()
    remark = models.CharField(max_length=50)
    photo=models.ImageField(default=0)
    status = models.CharField(max_length=25)
    companyid=models.ForeignKey(tbl_registration,on_delete=models.CASCADE)




    



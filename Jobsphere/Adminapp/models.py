from django.db import models




class tbl_district(models.Model):
    districtid = models.AutoField(primary_key=True)
    districtname = models.CharField(max_length=25)

class tbl_department(models.Model):
    departmentid=models.AutoField(primary_key=True)
    departmentname=models.CharField(max_length=25)
    
class tbl_batch(models.Model):
    batchid=models.AutoField(primary_key=True)
    batchname=models.CharField(max_length=25)

class tbl_location(models.Model):
    locationid=models.AutoField(primary_key=True)
    locationname=models.CharField(max_length=25)
    districtid=models.ForeignKey(tbl_district,on_delete=models.CASCADE)

class tbl_program(models.Model):
    programid=models.AutoField(primary_key=True)
    programname=models.CharField(max_length=25)
    departmentid=models.ForeignKey(tbl_department,on_delete=models.CASCADE)

from Guestapp.models import tbl_login


class tbl_student(models.Model):
    studentid=models.AutoField(primary_key=True)
    studentname=models.CharField(max_length=25)
    email=models.CharField(max_length=50)
    phone=models.BigIntegerField(max_length=10)
    gender=models.CharField(max_length=25)
    totalmark=models.FloatField(max_length=25)
    percentage=models.IntegerField(max_length=25)
    resume=models.ImageField()
    photo=models.ImageField()
    loginid=models.ForeignKey(tbl_login,on_delete=models.CASCADE)
    locationid=models.ForeignKey(tbl_location,on_delete=models.CASCADE)
    programid=models.ForeignKey(tbl_program,on_delete=models.CASCADE)
    batchid=models.ForeignKey(tbl_batch,on_delete=models.CASCADE)


class tbl_training(models.Model):
    classid=models.AutoField(primary_key=True)
    classname=models.CharField(max_length=25)
    scheduldate=models.DateField()
    classtype=models.CharField(max_length=25)
    hour=models.IntegerField(max_length=25)
    batchid=models.ForeignKey(tbl_batch,on_delete=models.CASCADE)
    programid=models.ForeignKey(tbl_program,on_delete=models.CASCADE)
    details=models.CharField(max_length=500)

from companyapp.models import tbl_jobpost
    
class tbl_request(models.Model):
    requestid=models.AutoField(primary_key=True)
    requestdate=models.DateField(auto_now_add=True)
    studentno=models.IntegerField(max_length=25)
    status=models.CharField(max_length=25)
    batchid=models.ForeignKey(tbl_batch,on_delete=models.CASCADE)
    programid=models.ForeignKey(tbl_program,on_delete=models.CASCADE)
    jobid=models.ForeignKey(tbl_jobpost,on_delete=models.CASCADE)

class tbl_scheduledetails(models.Model):
    scheduleid = models.AutoField(primary_key=True)
    scheduledate=models.DateField()
    stages = models.CharField(max_length=50)
    status = models.CharField(max_length=25)
    requestid=models.ForeignKey(tbl_request,on_delete=models.CASCADE)

class tbl_studentschedule(models.Model):
    studentscheduleid = models.AutoField(primary_key=True)
    requestid=models.ForeignKey(tbl_request,on_delete=models.CASCADE)
    scheduleid=models.ForeignKey(tbl_scheduledetails,on_delete=models.CASCADE,null=True)
    studentid=models.ForeignKey(tbl_student,on_delete=models.CASCADE)
    status = models.CharField(max_length=25)








# Create your models here.


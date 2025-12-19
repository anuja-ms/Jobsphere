
from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from Adminapp.models import tbl_district,tbl_department,tbl_batch,tbl_location,tbl_program, tbl_request, tbl_scheduledetails, tbl_student,tbl_training,tbl_studentschedule
from Guestapp.models import tbl_login,tbl_registration
from companyapp.models import tbl_jobpost
from email.message import EmailMessage
import smtplib
from django.views.decorators.cache import cache_control

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def index(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")

    # Pie Chart Data: Student Distribution by Program
    pie_labels = []
    pie_data = []
    
    student_distribution = tbl_student.objects.values('programid__programname').annotate(total_students=Count('studentid'))
    for entry in student_distribution:
        pie_labels.append(entry['programid__programname'])
        pie_data.append(entry['total_students'])

    # Bar Chart Data: Placed Students by Department
    bar_labels = []
    bar_data = []

    placed_students = tbl_studentschedule.objects.values('studentid__programid__departmentid__departmentname').annotate(total_students=Count('studentid'))
    for entry in placed_students:
        bar_labels.append(entry['studentid__programid__departmentid__departmentname'])
        bar_data.append(entry['total_students'])

    # Company List
    company_list = tbl_registration.objects.filter(loginid__status='accepted')  # Assuming 'status' field tracks confirmation

    return render(request, 'admin/index.html', {
        'pie_labels': pie_labels,
        'pie_data': pie_data,
        'bar_labels': bar_labels,
        'bar_data': bar_data,
        'company': company_list,
    })

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def district(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    return render(request, 'admin/district.html')
    
    

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def district_process (request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method == 'POST':
            dname = request.POST.get("districtname")     
            dob = tbl_district()
            dob.districtname = dname  
            if tbl_district.objects.filter(districtname=dname).exists():
                return HttpResponse("<script>alert('Alredy Exists..');window.location='/admin/district';</script>")
            else:
                dob.save() # insert query
                return HttpResponse("<script>alert('Sucessfuly inserted');window.location='/admin/district';</script>") 
    
    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def department(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    return render(request, 'admin/department.html')

    

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def department_process(request):
    logid=request.session.get('loginid')
    if logid:
        if request.method == 'POST':
            depname = request.POST.get("departmentname")    
            dep = tbl_department()
            dep.departmentname = depname  
            if tbl_department.objects.filter(departmentname=depname).exists():
                return HttpResponse("<script>alert('Alredy Exists..');window.location='/admin/department';</script>")
            else:
                dep.save() # insert query
                return HttpResponse("<script>alert('Sucessfuly inserted');window.location='/admin/department';</script>")
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")
    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)   
def batch(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    return render(request, 'admin/batch.html')
    
    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def batch_process(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method == 'POST':
            bname = request.POST.get("batchname")    
            batch = tbl_batch()
            batch.batchname = bname  
            if tbl_batch.objects.filter(batchname=bname).exists():
                return HttpResponse("<script>alert('Alredy Exists..');window.location='/admin/batch';</script>")
            else:
                batch.save() # insert query
                return HttpResponse("<script>alert('Sucessfuly inserted');window.location='/admin/batch';</script>")
    

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def location(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    districts=tbl_district.objects.all()
    return render(request,'admin/location.html',{'districts':districts})
    
    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def location_process(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")

    if request.method =="POST":

            districtid=request.POST.get("districtid")
            lname=request.POST.get("locationname")
            lob = tbl_location()
            lob.locationname=lname
            lob.districtid = tbl_district.objects.get(districtid=districtid)
            if tbl_location.objects.filter(locationname=lname,districtid=districtid).exists():
                return HttpResponse("<script>alert('Alredy Exists..');window.location='/admin/location';</script>")
            else:
                lob.save() # insert query
                return HttpResponse("<script>alert('Sucessfuly inserted');window.location='/admin/location';</script>")
    

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewdistricts(request):
    logid = request.session.get('loginid')

    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")

    districts = tbl_district.objects.all()
    return render(request, 'admin/viewdistricts.html', {'districts': districts})

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def deletedistricts(request,districtid):
    dob= tbl_district.objects.get(districtid=districtid)
    dob.delete()
    return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/admin/viewdistricts';</script>")

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewdepartment(request):
    department=tbl_department.objects.all()
    return render(request,'admin/viewdepartment.html',{'department':department})

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def deletedepartment(request,departmentid):
    dep= tbl_department.objects.get(departmentid=departmentid)
    dep.delete()
    return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/admin/viewdepartment';</script>")

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewbatch(request):
    batch=tbl_batch.objects.all()
    return render(request,'admin/viewbatch.html',{'batch':batch})

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def deletebatch(request,batchid):
    batch= tbl_batch.objects.get(batchid=batchid)
    batch.delete()
    return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/admin/viewbatch';</script>")

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewlocation(request):
    districts= tbl_district.objects.all()
    return render(request,'admin/viewlocation.html',{'districts':districts})


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def filllocation(request):
    did=int(request.POST.get("did"))
    location= tbl_location.objects.filter(districtid=did).values()
    return JsonResponse(list(location),safe=False)

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def deletelocation(request,locationid):
    location= tbl_location.objects.get(locationid=locationid)
    location.delete()
    return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/admin/viewlocation';</script>")

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def program(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    department=tbl_department.objects.all()
    return render(request,'admin/program.html',{'department':department})

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def program_process(request):
    if request.method =="POST":
        departmentid=request.POST.get("departmentid")
        pname=request.POST.get("programname")
        pob = tbl_program()
        pob.programname=pname
        pob.departmentid = tbl_department.objects.get(departmentid=departmentid)
        if tbl_program.objects.filter(programname=pname,departmentid=departmentid).exists():
            return HttpResponse("<script>alert('Alredy Exists..');window.location='/admin/program';</script>")
        else:
            pob.save() # insert query
            return HttpResponse("<script>alert('Sucessfuly inserted');window.location='/admin/program';</script>")
        
@cache_control(no_cache=True, must_revalidate=True, no_store=True)        
def viewprogram(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    departments=tbl_department.objects.all()
    return render(request,'admin/viewprogram.html',{'departments':departments})

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def deleteprogram(request,programid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    programs= tbl_program.objects.get(programid=programid)
    programs.delete()
    return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/admin/viewprogram';</script>")

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def student(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    district= tbl_district.objects.all()
    department= tbl_department.objects.all()
    batch= tbl_batch.objects.all()
    return render(request,'admin/student.html',{'department':department,'district':district,'batch':batch})


def student_process(request):
    
    if request.method == "POST":
        lob = tbl_login()
        lob.username = request.POST.get("username")
        lob.password = request.POST.get("password")
        lob.role = "student"
        lob.save()

        sob = tbl_student()
        sob.studentname = request.POST.get("studentname")
        sob.email = request.POST.get("email")
        sob.phone = request.POST.get("phone")
        sob.gender = request.POST.get("gender")
        sob.totalmark = request.POST.get("totalmark")
        sob.percentage = request.POST.get("percentage")
        sob.photo = request.FILES["photo"]
        sob.resume = request.FILES["resume"]
        sob.batchid = tbl_batch.objects.get(batchid=request.POST.get("batch"))
        sob.programid = tbl_program.objects.get(programid=request.POST.get("program"))
        sob.locationid = tbl_location.objects.get(locationid=request.POST.get("location"))
        sob.loginid = lob  
        sob.save()




        Email=request.POST.get('email')  # to address
        msg = EmailMessage()
        studentname = request.POST.get("studentname")
        username = request.POST.get("username")
        password = request.POST.get("password")

        msg.set_content(f"Haii {studentname},\n\n"
                f"Congratulations! You have successfully registered with JOB SPHERE. "
                f"We are excited to have you on board and look forward to supporting your career journey.\n\n"
                f"Your username: {username}\n"
                f"Your password: {password}")

        msg['Subject'] = "Registration Completed"
        msg['from'] = "jobsphereofficials@gmail.com"
        msg['To'] = {Email}
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login("jobsphereofficials@gmail.com","zazu efdk zmff zlnh")
            smtp.send_message(msg)

        

        return HttpResponse(
            "<script>alert('Successfully registered');"
            "window.location='/admin/student';</script>"
        )

def fillprogram(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    did=int(request.POST.get("did"))
    program= tbl_program.objects.filter(departmentid=did).values()
    return JsonResponse(list(program),safe=False)
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def training(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    department=tbl_department.objects.all()
    batch= tbl_batch.objects.all()
    return render(request,'admin/training.html',{'department':department,'batch':batch})

def training_process(request):
    
    if request.method == "POST":
        tob = tbl_training()
        tob.classname = request.POST.get("classname")
        tob.scheduldate= request.POST.get("date")
        tob.classtype = request.POST.get("classtype")
        tob.hour = request.POST.get("hour")
        tob.details = request.POST.get("details")
        tob.batchid = tbl_batch.objects.get(batchid=request.POST.get("batch"))
        tob.programid = tbl_program.objects.get(programid=request.POST.get("program"))
        tob.save()
        return HttpResponse(
            "<script>alert('Successfully registered');"
            "window.location='/admin/training';</script>"
        )


# Create your views here.
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewcompanydetails(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    registration= tbl_registration.objects.filter(loginid__status="Not Confirmed")  
    return render(request,'admin/viewcompanydetails.html',{'registration':registration})

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def companyvalidation(request,id):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    company = tbl_registration.objects.get(companyid=id)
    return render(request, "admin/companyvalidation.html", {'company': company})


def acceptcompany(request,id):
    login=tbl_login.objects.get(loginid=id)
    company = tbl_registration.objects.get(loginid=login)
    mailid = company.email
    login.status='accepted'
    login.save()
    # Email configuration
# Email configuration
    msg = EmailMessage()
    msg.set_content(f"""
    Dear {company.companyname},<br><br>

    We are pleased to inform you that your company registration request has been successfully <b>approved</b>.<br>
    You now have full access to your account and can start utilizing our platform's services to connect with potential candidates and manage your recruitment process efficiently.<br><br>

    <b>Next Steps:</b><br>
    - Log in to your account using your registered credentials.<br>
    - Update your company profile to enhance your visibility.<br>
    - Start posting job opportunities and engaging with talented professionals.<br><br>

    If you have any questions or need assistance, feel free to contact our support team at <b>jobsphereofficials@gmail.com</b>.<br><br>

    We are excited to have you onboard and look forward to a great collaboration!<br><br>

    <b>Best regards,</b><br>
    <b>Job Sphere Team</b>
    """, subtype="html")

    msg['Subject'] = "Your Company Registration Has Been Approved!"
    msg['From'] = 'jobsphereofficials@gmail.com'
    msg['To'] = mailid

    # Sending email via SMTP
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('jobsphereofficials@gmail.com', 'zazu efdk zmff zlnh')  # Use environment variables for credentials
        smtp.send_message(msg)

    return HttpResponse("<script>alert('Accepted..');window.location='/admin/viewcompanydetails';</script>")


    

def rejectcompany(request,id):
    login=tbl_login.objects.get(loginid=id)
    company = tbl_registration.objects.get(loginid=login)
    mailid = company.email
    login.status='rejected'
    login.save()
    # Email configuration
    msg = EmailMessage()
    msg.set_content(f"""
    Dear {company.companyname},<br><br>

    Thank you for your interest in registering with <b>Job Sphere</b>. After carefully reviewing your application, we regret to inform you that your registration request has not been approved at this time.<br><br>

    This decision may be due to:<br>
    - Incomplete or inaccurate information provided during registration.<br>
    - Your company not meeting our platform's eligibility criteria.<br>
    - Other internal review considerations.<br><br>

    If you believe this decision was made in error or would like further clarification, please feel free to contact our support team at <b>jobsphereofficials@gmail.com</b>. You are also welcome to reapply with the necessary corrections or additional details.<br><br>

    We appreciate your understanding and thank you for considering Job Sphere.<br><br>

    <b>Best regards,</b><br>
    <b>Job Sphere Team</b>
    """, subtype="html")

    msg['Subject'] = "Company Registration Request - Status Update"
    msg['From'] = 'jobsphereofficials@gmail.com'
    msg['To'] = mailid

    # Sending email via SMTP
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('jobsphereofficials@gmail.com', 'zazu efdk zmff zlnh')  # Use environment variables for credentials
        smtp.send_message(msg)

    return HttpResponse("<script>alert('Rejected..');window.location='/admin/viewcompanydetails';</script>")




@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewtraining(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    training=tbl_program.objects.all()
    trainingclass=tbl_training.objects.all()
    return render(request,'admin/viewtraining.html',{'training':training,'trainingclass':trainingclass})


def filltraining(request):
    pid=int(request.POST.get("pid"))
    training= tbl_training.objects.filter(programid=pid).values('batchid__batchname', 'classname', 'scheduldate', 'classtype', 'hour', 'details', 'classid')
    return JsonResponse(list(training),safe=False)

def deletetraining(request,classid):
    training= tbl_training.objects.get(classid=classid)
    training.delete()
    return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/admin/viewtraining';</script>")


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def jobpostsviews(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    jobposts=tbl_jobpost.objects.filter(status='Available')
    return render(request,'admin/jobpostsviews.html',{'jobposts':jobposts})



@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewjobposts(request,jobid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    department= tbl_department.objects.all()
    batch= tbl_batch.objects.all()
    jobposts= tbl_jobpost.objects.get(jobid=jobid)  
    return render(request,'admin/viewjobposts.html',{'jobposts':jobposts,'department':department,'batch':batch})

def viewjobposts_process(request):
   
    if request.method == "POST":
        vob = tbl_request()
        # jobid=tbl_jobpost.objects.get(jobid=jobid) 
        vob.studentno = request.POST.get("Studentno")
        vob.batchid = tbl_batch.objects.get(batchid=request.POST.get("batch"))
        vob.jobid = tbl_jobpost.objects.get(jobid=request.POST.get("jobpost"))
        vob.programid = tbl_program.objects.get(programid=request.POST.get("program"))
        vob.status = "requested"
        vob.save()
        return HttpResponse(
            "<script>alert('Successfull');"
            "window.location='/admin/jobpostsviews';</script>"
        )
@cache_control(no_cache=True, must_revalidate=True, no_store=True)   
def viewschedules(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    schedules=tbl_scheduledetails.objects.all()
    return render(request,'admin/viewschedules.html',{'schedules':schedules})
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def sendstudentrequest(request,id):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    student = tbl_scheduledetails.objects.get(scheduleid=id)
    department= tbl_department.objects.all()
    batch= tbl_batch.objects.all()
    return render(request, "admin/sendstudentrequest.html", {'student':student,'department':department,'batch':batch})


def fillstudent(request):
        lid = int(request.POST.get("lid"))
        jid=int(request.POST.get("jobid"))
        batch=int(request.POST.get("batch"))
        job=tbl_jobpost.objects.get(jobid=jid)
        student= tbl_student.objects.filter(programid=lid,percentage__gte=job.cutoff,batchid=batch).values()
        return JsonResponse(list(student), safe=False)

def studnetrequest_process(request):
    if request.method == "POST":
        
        students = request.POST.getlist("selected_students[]")
        scheduleid = request.POST.get("scheduleid")  
        request_id = request.POST.get("requestid")  

        for p in students:
            student = tbl_student.objects.get(studentid=p)
            request_instance = tbl_request.objects.get(requestid=request_id)
            schedule_instance = tbl_scheduledetails.objects.get(scheduleid=scheduleid)

            sob = tbl_studentschedule()
            sob.studentid = student
            sob.requestid = request_instance
            sob.scheduleid = schedule_instance
            sob.status = "passed" 
            sob.save()

        return HttpResponse("<script>alert('Successfully Inserted'); window.location='/admin/viewschedules/';</script>")

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewstudent(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    student=tbl_student.objects.all()
    department=tbl_department.objects.all()
    batch= tbl_batch.objects.all()

    return render(request,'admin/viewstudent.html',{'student':student,'department':department,'batch':batch})


def fillstudents(request):
    sid=int(request.POST.get("sid"))
    students = tbl_student.objects.filter(programid=sid).values('studentname','gender','email','phone','totalmark','percentage','studentid','photo','resume')
    return JsonResponse(list(students), safe=False)



@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def sendcompanyrequest(request,id):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    student = tbl_request.objects.get(requestid=id)
    students= tbl_student.objects.filter(batchid=student.batchid,programid=student.programid)
    
    return render(request, "admin/sendcompanyrequest.html", {'student':student,'students':students})



def sendcompanyrequest_process(request):
    
    if request.method == "POST":
        students = request.POST.getlist("selected_students[]")
        request_id = request.POST.get("requestid")

        for p in students:
            student = tbl_student.objects.get(studentid=p)
            request_instance = tbl_request.objects.get(requestid=request_id)

            sob = tbl_studentschedule()
            sob.studentid = student
            sob.requestid = request_instance
            sob.status = "passed"
            sob.save()
        request_instance = tbl_request.objects.get(requestid=request_id)
        request_instance.status='Assigned'
        request_instance.save()
        return HttpResponse("<script>alert('Successfully Inserted'); window.location='/admin/viewacceptedpost/';</script>")


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def viewacceptedpost(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    req=tbl_request.objects.filter(status='Accepted')
    return render(request,'admin/viewacceptedpost.html',{'req':req})
@cache_control(no_cache=True, must_revalidate=True, no_store=True)        
def editdistrict(request,districtid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method=='POST':
        dname=request.POST.get("txtdistrict")
        dis = tbl_district.objects.get(districtid=districtid)
        dis.districtname = dname
        dis.save()
        return viewdistricts(request)
    dis = tbl_district.objects.get(districtid=districtid)
    return render(request,"Admin/editdistrict.html",{'dis':dis})


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def editbatch(request,batchid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method=='POST':
        bname=request.POST.get("txtbatch")
        bat = tbl_batch.objects.get(batchid=batchid)
        bat.batchname = bname
        bat.save()
        return viewbatch(request)
    bat = tbl_batch.objects.get(batchid=batchid)
    return render(request,"Admin/editbatch.html",{'bat':bat})
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def editdepartment(request,departmentid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method=='POST':
        dname=request.POST.get("txtdepartment")
        dat = tbl_department.objects.get(departmentid=departmentid)
        dat.departmentname = dname
        dat.save()
        return viewdepartment(request)
    dat = tbl_department.objects.get(departmentid=departmentid)
    return render(request,"Admin/editdepartment.html",{'dat':dat})

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def editlocation(request, locationid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method == 'POST':
        locationname = request.POST.get("locationname")
        districtid = request.POST.get("districtid")
        lob = tbl_location.objects.get(locationid=locationid)
        lob.locationname = locationname
        lob.districtid = tbl_district.objects.get(districtid=districtid)
        lob.save()
        return HttpResponse("<script>alert('Successfully Updated..');window.location='/admin/viewlocation';</script>")
    else:
        location = tbl_location.objects.get(locationid=locationid)
        district = tbl_district.objects.all()
        return render(request,"Admin/editlocation.html",{'location':location,'district':district})
    
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def editprogram(request, programid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method == 'POST':
        programname = request.POST.get("programname")
        departmentid = request.POST.get("departmentid")
        lob = tbl_program.objects.get(programid=programid)
        lob.programname = programname
        lob.departmentid = tbl_department.objects.get(departmentid=departmentid)
        lob.save()
        return HttpResponse("<script>alert('Successfully Updated..');window.location='/admin/viewprogram';</script>")
    else:
        program = tbl_program.objects.get(programid=programid)
        department = tbl_department.objects.all()
        return render(request,"Admin/editprogram.html",{'program':program,'department':department})
    
@cache_control(no_cache=True, must_revalidate=True, no_store=True)    
def edittraining(request, classid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    batch = tbl_batch.objects.all()
    if request.method == 'POST':
        classname = request.POST.get("classname")
        classtype = request.POST.get("classtype")
        hour = request.POST.get("hour")
        batchid = request.POST.get("batchid")
        details = request.POST.get("details")
        tob = tbl_training.objects.get(classid=classid)
        tob.batchid = tbl_batch.objects.get(batchid=batchid)
        tob.classname = classname
        tob.classtype= classtype
        tob.hour = hour
        tob.details = details
       
        tob.save()
        return HttpResponse("<script>alert('Successfully Updated..');window.location='/admin/viewtraining';</script>")
    else:
        training = tbl_training.objects.get(classid=classid)
        return render(request,"Admin/edittraining.html",{'training':training,'batch':batch})
    

def deletestudent(request,studentid):
    student= tbl_student.objects.get(studentid=studentid)
    student.delete()
    return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/admin/viewstudent';</script>")



@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def editstudent(request,studentid):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method == 'POST':
        studentname = request.POST.get("studentname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        mark=request.POST.get("totalmark")
        percentage=request.POST.get("percentage")
        gender=request.POST.get("gender")
        sob = tbl_student.objects.get(studentid=studentid)
        sob.studentname = studentname
        sob.email= email
        sob.phone = phone
        sob.totalmark = mark
        sob.percentage = percentage
        sob.gender = gender
        if len(request.FILES) != 0:
            sob.photo = request.FILES["photo"]
        else:
            # No new image uploaded, keep the old image
            old_image = request.POST.get("oldimage")
            sob.photo = old_image
        if len(request.FILES) != 0:
            sob.resume = request.FILES["resume"]
        else:
            # No new image uploaded, keep the old image
            old_resume = request.POST.get("oldresume")
            sob.resume = old_resume
        sob.save()

        return HttpResponse("<script>alert('Successfully Updated..');window.location='/admin/viewstudent';</script>")
    else:
        student = tbl_student.objects.get(studentid=studentid)
        return render(request,"Admin/editstudent.html",{'student':student})
    


from django.shortcuts import render
from django.db.models import Count


def pie_chart(request):
    labels = []
    data = []

    queryset = tbl_student.objects.values('programid__programname').annotate(total_students=Count('studentid'))
    for s in queryset:
        labels.append(s['programid__programname'])
        data.append(s['total_students'])

    return render(request, 'Admin/piechartstubasedstudent.html', {
        'labels': labels,
        'data': data,
    })

import json  # Import JSON for safe data serialization

def bar_chart(request):
    labels = []
    data = []

    # Query database for department-wise student counts
    queryset = (
        tbl_studentschedule.objects
        .values('studentid__programid__departmentid__departmentname')
        .annotate(total_students=Count('studentid'))
    )

    # Debug: Print queryset results in terminal
    print("Queryset Data:", list(queryset))  

    for s in queryset:
        labels.append(s['studentid__programid__departmentid__departmentname'])
        data.append(s['total_students'])

    # Debug: Print labels and data before sending to the template
    print("Labels:", labels)
    print("Data:", data)

    # Convert lists to JSON-safe format before passing to template
    return render(request, 'Admin/barchartplacedstud.html', {
        'labels': json.dumps(labels),
        'data': json.dumps(data),
    })

def companydetails(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    company= tbl_registration.objects.filter(loginid__status="accepted")  
    return render(request,'admin/reportcompanydetails.html',{'company':company}) 



from django.shortcuts import render
from django.db.models import Count
from .models import tbl_student, tbl_studentschedule

def combined_charts(request):
    # Pie Chart Data: Student Distribution by Program
    pie_labels = []
    pie_data = []
    
    student_distribution = tbl_student.objects.values('programid__programname').annotate(total_students=Count('studentid'))
    for entry in student_distribution:
        pie_labels.append(entry['programid__programname'])
        pie_data.append(entry['total_students'])

    # Bar Chart Data: Placed Students by Department
    bar_labels = []
    bar_data = []

    placed_students = tbl_studentschedule.objects.values('studentid__programid__departmentid__departmentname').annotate(total_students=Count('studentid'))
    for entry in placed_students:
        bar_labels.append(entry['studentid__programid__departmentid__departmentname'])
        bar_data.append(entry['total_students'])

    # Company List
    company_list = tbl_registration.objects.filter(loginid__status='accepted')  # Assuming 'status' field tracks confirmation

    return render(request, 'Admin/combinedreport.html', {
        'pie_labels': pie_labels,
        'pie_data': pie_data,
        'bar_labels': bar_labels,
        'bar_data': bar_data,
        'company': company_list,
    })

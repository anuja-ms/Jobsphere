from email.message import EmailMessage
import random
import smtplib
import string
from django.http import HttpResponse, JsonResponse 
from django.shortcuts import render,redirect
from Adminapp.models import tbl_district, tbl_location, tbl_student
from Guestapp.models import tbl_login,tbl_registration



def login(request):
    return render(request, 'guest/login.html')


def login_process (request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        if tbl_login.objects.filter(username=username, password=password).exists():
            logindata = tbl_login.objects.get(username=username, password=password)
            request.session['loginid'] = logindata.loginid
            role = logindata.role
            if role == "admin":
                return redirect('/admin/index')
            elif role =="company":
                if logindata.status=="accepted":

                   return redirect('/company/index')
            else:
                return redirect('/student/index')
        else:
            context = {"error": "Incorrect username or password"}
            return render (request, "guest/login.html", context)
        
    
def index(request):
    return render(request, 'guest/index.html')



def registration(request):
    district= tbl_district.objects.all()
    return render(request,'guest/registration.html',{'district':district})




def filllocation(request):
    did=int(request.POST.get("did"))
    location= tbl_location.objects.filter(districtid=did).values()
    return JsonResponse(list(location),safe=False)



def registration_process(request):
    if request.method == "POST":
        lob = tbl_login()
        lob.username = request.POST.get("username")
        lob.password = request.POST.get("password")
        lob.role = "company"
        lob.status="Not Confirmed"
        lob.save()

        rob = tbl_registration()
        rob.companyname = request.POST.get("companyname")
        rob.email = request.POST.get("email")
        rob.phone = request.POST.get("phone")
        rob.description = request.POST.get("description")
        rob.idproof= request.FILES["idproof"]
        rob.logo = request.FILES["logo"]
        rob.locationid = tbl_location.objects.get(locationid=request.POST.get("location"))
        rob.loginid = lob  
        rob.save()
        return HttpResponse(
            "<script>alert('Successfully registered');"
            "window.location='/registration';</script>"
        )
    



    
def companyvalidation(request,companyid):
    company = tbl_registration.objects.filter(companyid=companyid)
    return render(request, "admin/companyvalidation.html", {'company':company})





def about(request):
    return render(request, 'guest/about.html')




def forgotpassword(request):
    if request.method == 'POST':
        uname = request.POST.get("name")

        # Check if user exists in customer or company tables
        if tbl_registration.objects.filter(loginid__username=uname).exists():
            user = tbl_registration.objects.get(loginid__username=uname)
            email = user.email
            name = user.companyname
           
        elif tbl_student.objects.filter(loginid__username=uname).exists():
            user = tbl_student.objects.get(loginid__username=uname)
            email = user.email
            name = user.studentname
        else:
            return HttpResponse("<script>alert('No user found with this username.');window.location='/forgotpassword';</script>")

        # Generate a new password
        characters = string.ascii_letters + string.digits
        new_password = ''.join(random.choice(characters) for _ in range(8))

        # Update the password in the database
        login_instance = tbl_login.objects.get(username=uname)
        login_instance.password = new_password  # Ideally, hash this password!
        login_instance.save()

        # Send email with the new password
        msg = EmailMessage()
        msg.set_content(f'Hi {name}, Your new password to log in is: {new_password}')
        msg['Subject'] = "Password Reset Request"
        msg['From'] = 'jobsphereofficials@gmail.com'
        msg['To'] = email

        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('jobsphereofficials@gmail.com', 'zazu efdk zmff zlnh')  # Ensure this is an App Password
                smtp.send_message(msg)
            return HttpResponse("<script>alert('Login with the new password sent to your email.');window.location='/login';</script>")
        except Exception as e:
            return HttpResponse(f"<script>alert('Email sending failed: {e}');window.location='/forgotpassword';</script>")

    return render(request, "guest/forgotpassword.html")




# Create your views here.

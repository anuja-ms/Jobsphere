from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from Adminapp.models import tbl_program, tbl_student, tbl_studentschedule, tbl_training
from django.views.decorators.cache import cache_control

# Create your views here.
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def index(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    return render(request, 'student/index.html')
    
    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewscheduledetails(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    stu=tbl_student.objects.get(loginid=request.session['loginid'])
    schedules=tbl_studentschedule.objects.filter(studentid=stu)
    return render(request,'student/viewscheduledetails.html',{'schedules':schedules})
    
    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewtrainings(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    stu = tbl_student.objects.get(loginid=request.session['loginid'])
    trainingclass = tbl_training.objects.filter(programid=stu.programid)
    return render(request, 'student/viewtrainings.html',{'trainingclass': trainingclass})
    

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def studentprofile(request):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    stu = tbl_student.objects.get(loginid=request.session['loginid']).studentid
    student=tbl_student.objects.get(studentid=stu)
    return render(request, 'student/studentprofile.html', {'student': student})
    
     
@cache_control(no_cache=True,must_revalidate=True,no_store=True)    
def editstudent_profile(request, student_id):
    logid = request.session.get('loginid')
    if not logid:
        return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")
    if request.method == "POST":
            student=tbl_student.objects.get(studentid=student_id)
            student.studentname = request.POST['name']
            student.email = request.POST['email']
            student.phone = request.POST['phone']
            student.gender = request.POST['gender']
            student.totalmark = request.POST['totalmark']
            student.percentage = request.POST['percentage']
            student.locationid.locationname = request.POST['location']
            student.programid.programname = request.POST['program']
            student.batchid.batchname = request.POST['batch']
        
            if 'photo' in request.FILES:
                student.photo = request.FILES['photo']


            if 'resume' in request.FILES:
                student.resume = request.FILES['resume']
            
            student.save()
            return redirect('studentprofile')
    
    student = get_object_or_404(tbl_student, studentid=student_id)
    return render(request, 'student/editstudent_profile.html', {'student': student})
    


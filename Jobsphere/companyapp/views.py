from pyexpat.errors import messages
from django.shortcuts import redirect, render
from django.http import HttpResponse,JsonResponse
from django.shortcuts import get_object_or_404
from Adminapp.models import tbl_request, tbl_scheduledetails, tbl_student, tbl_studentschedule
from companyapp.models import tbl_jobpost
from Guestapp.models import tbl_registration
import xlwt
from datetime import date
from django.views.generic import View
from django.views.decorators.cache import cache_control



# Create your views here.
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def index(request):
    logid=request.session.get('loginid')
    if logid:
        return render(request, 'company/index.html')
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def jobpost(request):
    logid=request.session.get('loginid')
    if logid:
        return render(request,'company/jobpost.html')
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def jobpost_process(request):
    logid=request.session.get('loginid')
    if logid:
        if request.method == "POST":
            job = tbl_jobpost()
            job.requirment= request.POST.get("requirment")
            comid=tbl_registration.objects.get(loginid=request.session['loginid'])
            job.cutoff= request.POST.get("cutoff")
            job.applicationend = request.POST.get("enddate")
            job.remark = request.POST.get("remark")
            job.photo = request.FILES["photo"]
            job.status = "Available"
            job.companyid=comid
            job.save()
    
            expired_jobs = tbl_jobpost.objects.filter(status="Available", applicationend__lt=date.today())
            for job in expired_jobs:
                    job.status = "Closed"
                    job.save()
        return HttpResponse("<script>alert('Accepted..');window.location='/company/jobpost';</script>")
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewavailable(request):
    logid=request.session.get('loginid')
    if logid:
        available=tbl_jobpost.objects.filter(status='Available')
        return render(request,'company/viewavailable.html',{'available':available})
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def deleteavailable(request,jobid):
    logid=request.session.get('loginid')
    if logid:
        jobpost= tbl_jobpost.objects.get(jobid=jobid)
        jobpost.delete()
        return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/company/viewavailable';</script>")
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")
    


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def deleteunavailable(request,jobid):
    logid=request.session.get('loginid')
    if logid:
        jobpost= tbl_jobpost.objects.get(jobid=jobid)
        jobpost.delete()
        return HttpResponse("<script>alert('Sucessfuly Deleted');window.location='/company/viewunavailable';</script>")
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")
    

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewrequest(request):
    logid=request.session.get('loginid')
    if logid:
        requests=tbl_request.objects.filter(status='requested')
        #  job=tbl_jobpost.objects.all()
        return render(request,'company/viewrequest.html',{'requests':requests})
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def request_process(request,id):
    logid=request.session.get('loginid')
    if logid:
        request=tbl_request.objects.get(requestid=id)
        request.status='Accepted'
        request.save()
        return HttpResponse("<script>alert('Accepted..');window.location='/company/viewrequest';</script>")
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def rejectrequest(request,id):
    logid=request.session.get('loginid')
    if logid:
        request=tbl_request.objects.get(requestid=id)
        request.status='rejected'
        request.save()
        return HttpResponse("<script>alert('Rejected..');window.location='/company/viewrequest';</script>")
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")
    


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def seerequest(request):
    logid=request.session.get('loginid')
    if logid:
        comid=tbl_registration.objects.get(loginid=request.session['loginid'])
        jobs=tbl_jobpost.objects.filter(companyid=comid)
        return render(request,'company/seerequest.html',{'jobs':jobs})
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def fillrequest(request):
    logid=request.session.get('loginid')
    if logid:
        did=int(request.POST.get("did"))
        requests= tbl_request.objects.filter(jobid=did,status='Assigned').values('requestid','batchid__batchname','studentno','programid__departmentid__departmentname','programid__programname')
        return JsonResponse(list(requests),safe=False)
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def schedulejobs(request,id):
    logid=request.session.get('loginid')
    if logid:
        request.session['requestid']=id
        #stu=tbl_studentschedule.objects.filter(requestid=id)
        details = tbl_scheduledetails.objects.filter(requestid=id)
        
        # Extracting the stage values from the details queryset
        existing_stages = details.values_list('stages', flat=True)
        
        options = {
            'aptitude': 'Aptitude',
            'aptitude_technical': 'Aptitude & Technical',
            'interview': 'Interview',
            'technical_hr': 'Technical & Hr',
            'hr': 'Hr',
            'aptitude_technical_hr': 'Aptitude, Technical & Hr',
            'completed': 'Completed'
        }

        # Pass both the options and existing stages to the template
        return render(request, 'company/schedulejobs.html', {
            'details': details,
            'options': options,
            'existing_stages': existing_stages,
            'requestid':id
        })
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def fillstudentscompany(request):
    logid=request.session.get('loginid')
    if logid:
        requestid=int(request.POST.get("requestid"))
        requests= tbl_studentschedule.objects.filter(requestid=requestid,status='passed').values('studentid__studentid','studentid__photo','studentid__studentname','studentid__email','studentid__percentage')
        return JsonResponse(list(requests),safe=False)
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def schedulejobs_process(request):
    logid=request.session.get('loginid')
    if logid:
        if request.method == "POST":
            # Get the selected student IDs from the form
            students = request.POST.getlist("selected_students[]")
            hidstudents=request.POST.getlist("selected_students1[]")
            if students:
                # If there are selected students, process them
                selected_students = [student for student in students ]
                unselected_students = [student for student in hidstudents if student not in selected_students]
                
                # You can print or process the selected/unselected students
            
            request_id = request.POST.get("requestid")
            stages = request.POST.get("stage")
            date = request.POST.get("schedule_date")
            if stages == "completed":
                rob=tbl_request.objects.get(requestid=request_id)
                rob.status='completed'
                rob.save()
                details=tbl_scheduledetails.objects.filter(requestid=request_id)
                if details:
                    for detail in details:
                        obj = tbl_scheduledetails.objects.get(scheduleid=detail.scheduleid)
                        obj.status='completed'
                        obj.save()
                request_instance = tbl_request.objects.get(requestid=request_id)
                # return HttpResponse(schedule_instance)
                schedule_instance = tbl_scheduledetails()
                schedule_instance.scheduledate = date
                schedule_instance.stages = stages
                schedule_instance.requestid = request_instance
                schedule_instance.status = "scheduled"
                schedule_instance.save()
                for student_id in selected_students:
                    # return HttpResponse(student_id)
                    student = tbl_student.objects.get(studentid=student_id)
                    student_schedule = tbl_studentschedule.objects.get(studentid=student,requestid=request_instance)
                    student_schedule.status = "selected"
                    student_schedule.scheduleid = schedule_instance
                    student_schedule.save()
                    
                for student_id in unselected_students:
                    # return HttpResponse(student_id)
                    student = tbl_student.objects.get(studentid=student_id)
                    student_schedule = tbl_studentschedule.objects.get(studentid=student,requestid=request_instance)
                    student_schedule.status = "failed"
                    student_schedule.save()
            else:
                details=tbl_scheduledetails.objects.filter(requestid=request_id)
                if details:
                    for detail in details:
                        obj = tbl_scheduledetails.objects.get(scheduleid=detail.scheduleid)
                        obj.status='completed'
                        obj.save()
                request_instance = tbl_request.objects.get(requestid=request_id)

                schedule_instance = tbl_scheduledetails()
                schedule_instance.scheduledate = date
                schedule_instance.stages = stages
                schedule_instance.requestid = request_instance
                schedule_instance.status = "scheduled"
                schedule_instance.save()
                # return HttpResponse(schedule_instance)

                for student_id in selected_students:
                    # return HttpResponse(student_id)
                    student = tbl_student.objects.get(studentid=student_id)
                    student_schedule = tbl_studentschedule.objects.get(studentid=student,requestid=request_instance)
                    student_schedule.status = "passed"
                    student_schedule.scheduleid = schedule_instance
                    student_schedule.save()
                    
                for student_id in unselected_students:
                    # return HttpResponse(student_id)
                    student = tbl_student.objects.get(studentid=student_id)
                    student_schedule = tbl_studentschedule.objects.get(studentid=student,requestid=request_instance)
                    student_schedule.status = "failed"
                    student_schedule.save()

            return HttpResponse("<script>alert('Successfully Scheduled'); window.location='/company/seerequest/';</script>")
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")




@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def editavailable(request, jobid):
    logid=request.session.get('loginid')
    if logid:
        job = get_object_or_404(tbl_jobpost, jobid=jobid)  # Get job or return 404 if not found

        if request.method == "POST":
            job.requirment = request.POST["requirement"]
            job.cutoff = request.POST["cutoff"]
            job.applicationend = request.POST["applicationend"]
            job.remark = request.POST["remark"]

            if "photo" in request.FILES:
                job.photo = request.FILES["photo"]

            job.save()
            return redirect("viewavailable")  # Redirect to job listing page

        return render(request, "company/editavailable.html", {"job": job})
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def companyprofile(request):
    logid=request.session.get('loginid')
    if logid:
        """ View function to display a specific company profile """
        companyid=tbl_registration.objects.get(loginid=request.session['loginid']).companyid
        company =tbl_registration.objects.get(companyid=companyid)
        return render(request, 'company/companyprofile.html', {'company': company})
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def editprofile(request):
    logid=request.session.get('loginid')
    if logid:
        companyid=tbl_registration.objects.get(loginid=request.session['loginid']).companyid
        company = tbl_registration.objects.get(companyid=companyid)  # Fetch the company details
        return render(request, 'company/editprofile.html', {'company': company})
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def editprofileinsert(request):
    logid=request.session.get('loginid')
    if logid:
        if request.method == "POST":
            companyid=tbl_registration.objects.get(loginid=request.session['loginid']).companyid
            company = tbl_registration.objects.get(companyid=companyid)
            company.companyname = request.POST['name']
            company.email = request.POST['email']
            company.phone = request.POST['phone']
            company.locationid.locationname = request.POST['location']
            company.description = request.POST['description']

            if 'logo' in request.FILES:
                company.logo = request.FILES['logo']
            
            company.save()
            return redirect('companyprofile')
            
        return render(request, "company/editprofile.html", {"company": company})
    else:
        return HttpResponse("<script>alert('Authentication required Please login first);window.location='/login';</script>")



class placedlistreport(View):
    def get(self, request):
        logid = request.session.get('loginid')
        if logid:
            response = HttpResponse(content_type='application/ms-excel')
            response['Content-Disposition'] = 'attachment; filename="studentlist.xls"'

            wb = xlwt.Workbook(encoding='utf-8')
            ws = wb.add_sheet('Sheet1')

            # Define the column headings
            row_num = 0
            columns = [ 'Employee name', 'Program', 'Role', 'Batch']
            for col_num, column_title in enumerate(columns):
                ws.write(row_num, col_num, column_title)

            # Query the data with status='Completed'
            queryset = tbl_studentschedule.objects.filter(status='selected').values_list(
                'studentid__studentname',
                'requestid__programid__programname',
                'requestid__jobid__remark',
                'requestid__batchid__batchname'
            )

            for row in queryset:
                row_num += 1
                for col_num, cell_value in enumerate(row):
                    ws.write(row_num, col_num, cell_value)

            wb.save(response)
            return response
        else:
            return HttpResponse("<script>alert('Authentication required. Please login first');window.location='/login';</script>")

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def logout(request):
    request.session.clear()
    return redirect('/')







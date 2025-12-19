from django.urls import path
from . import views


urlpatterns = [
    
   path('index/', views.index,name="indexcompany"),
   path('jobpost/',views.jobpost,name='jobpost'),
   path('jobpost_process/',views.jobpost_process,name='jobpost_process'),
   path('viewavailable/',views.viewavailable,name='viewavailable'),
 
   path('deleteavailable/<jobid>',views.deleteavailable,name='deleteavailable'),
   path('deleteunavailable/<jobid>',views.deleteunavailable,name='deleteunavailable'),
   path('viewrequest/',views.viewrequest,name='viewrequest'),
   path('request_process/<id>',views.request_process,name='request_process'),
   path('rejectrequest/<id>',views.rejectrequest,name='rejectrequest'),
   path('seerequest/',views.seerequest,name='seerequest'),
   path('fillrequest',views.fillrequest,name='fillrequest'),
   path('schedulejobs/<id>',views.schedulejobs,name='schedulejobs'),
   path('schedulejobs_process/',views.schedulejobs_process,name='schedulejobs_process'),
   path('fillstudentscompany',views.fillstudentscompany,name='fillstudentscompany'),
   path('editavailable/<jobid>',views.editavailable,name='editavailable'),
   path('companyprofile/',views.companyprofile,name='companyprofile'),
   path('editprofile/',views.editprofile,name='editprofile'),
   path('editprofileinsert/',views.editprofileinsert,name='editprofileinsert'),
   path('export_excel/', views.placedlistreport.as_view(), name='export_excel'),
   path('logout/',views.logout,name='logout'),






]
from django.urls import path
from . import views 
urlpatterns = [
    path('index/',views.index,name='index'),
    path('viewscheduledetails/',views.viewscheduledetails,name="viewscheduledetails"),
    path('viewtrainings',views.viewtrainings,name='viewtrainings'),
    path('studentprofile',views.studentprofile,name='studentprofile'),
    path('editstudent_profile/<student_id>',views.editstudent_profile,name='editstudent_profile'),
   





]
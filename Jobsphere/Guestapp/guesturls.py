from django.urls import path
from . import views  

urlpatterns = [
    path('login/', views.login,name="login"),
    path('login_process/', views.login_process,name="login_process"),
    path('', views.index,name='indexguest'),
    path('registration/',views.registration,name='registration'),
    path('registration_process/',views.registration_process,name='registration_process'),
    path('about/', views.about, name="about"),
    path('forgotpassword/', views.forgotpassword, name="forgotpassword"),
   
]
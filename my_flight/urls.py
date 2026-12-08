"""
URL configuration for my_flight project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from my_flight import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage),
    path('aboutus/', views.myaboutus ,name="my-about-us"),
    path('contactus1/', views.mycontactus),
    path('Ourhistory/', views.myhistory),
    path('forms/', views.myforms),
    path('calculate/', views.calculator),
    path('checkbox/'  ,  views.django_template),
    path('ourservices/'  ,  views.ourservices),
    path('contactus/'  ,  views.contactus),
    path('student/'  ,  views.student_api),
    
    
]

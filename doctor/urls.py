"""
URL configuration for hospital_sys project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from django.urls import path, include
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('create_doctor',views.create_doctor,name='create_doctor'),
    path('higher_salary/', views.higher_salary, name='higher_salary'),
    path('neurology_doctors/', views.neurology_doctors, name='neurology_doctors'),
    path('date_range/', views.date_range, name='date_range'),
    path('update/<int:pk>',views.update, name='update'),
    path('delete/<int:pk>',views.delete, name='delete'),

]

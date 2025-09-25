from django.http import HttpResponse
from django.shortcuts import render, redirect

from .forms import DoctorForm
from .models import Doctors
from datetime import date

# Create your views here.
def index(request):
    doctors = Doctors.objects.all().order_by('name')
    return render(request,'index.html',{'doctors':doctors})

def create_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = DoctorForm()
    return render(request,'create_doctor.html',{'form':form})

# 2 salary greater than 3000
def higher_salary(request):
    doctors = Doctors.objects.filter(
        salary__gt=3000
    ).order_by('name')
    return render(request, 'index.html', {'doctors': doctors,'title':"the list of doctors whose salary is higher than $3000."})

# 3 Neurological doctor
def neurology_doctors(request):
    doctors = Doctors.objects.filter(
        specialization='Neurology'
    ).order_by('name')
    return render(request, 'index.html', {'doctors': doctors,'title':"the information of all Neurology specialists"})

# 4 Rate of date
def date_range(request):
    start_date = date(2025,1,1)
    end_date = date(2025,6,30)

    doctors = Doctors.objects.filter(
        joining_date__range=[start_date,end_date]
    ).order_by('name')
    return render(request, 'index.html', {'doctors': doctors,'title':'list of doctors’ information within the date of joining between 2025-01-01 and 2025-06-30'})

def update(request,pk):
    doctors = Doctors.objects.get(pk=pk)
    if request.method == 'POST':
        form = DoctorForm(request.POST,instance=doctors)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = DoctorForm(instance=doctors)
    return render(request,'create_doctor.html',{'form':form,'title':'Update'})

def delete(request,pk):
    doctor = Doctors.objects.get(pk=pk)
    doctor.delete()
    return redirect('index')


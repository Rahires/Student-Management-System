from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .models import Student
from django.http import HttpResponse

# Create your views here.
def Login(request):
    if request.method=="POST":
        username=request.POST.get("Username")
        password=request.POST.get("Password")
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('Dashboard')
        else:
            return redirect('Login')
    return render(request,'Student/Login.html')

@login_required(login_url='Login')
def Dashboard(request):
    students=Student.objects.all()
    return render(request,'Student/Dashboard.html',{"Students":students})

@login_required(login_url='Login')
def Form(request):
    if request.method=="POST":
        Name=request.POST.get("Name")
        Class=request.POST.get("Class")
        Address=request.POST.get("Address")
        Email=request.POST.get("Email")
        Mob=request.POST.get("Mob")
        student=Student.objects.create(Name=Name,Class=Class,Address=Address,Email=Email,Mob=Mob)
        student.save()
        return redirect('Dashboard')
    return render(request,'Student/Form.html')

@login_required(login_url='Login')
def Delete(request,pk):
    student=Student.objects.get(pk=pk)
    student.delete()
    return redirect('Dashboard')

@login_required(login_url='Login')
def Edit(request,pk):
    student=Student.objects.get(pk=pk)
    if request.method=="POST":
        student.Name=Name=request.POST.get("Name")
        student.Class=Class=request.POST.get("Class")
        student.Address=Address=request.POST.get("Address")
        student.Email=Email=request.POST.get("Email")
        student.Mob=Mob=request.POST.get("Mob")
        student.save()
        return redirect('Dashboard')
    else:
        return render(request,'Student/Edit.html',{"Student":student})

@login_required(login_url='Login')
def Logout(request):
    logout(request)
    return redirect('Login')
from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import JobApplication
from .forms import JobApplicationForm
from django.contrib.auth import authenticate , login
from django.contrib import messages
from django.contrib.auth.models import User

# Create your views here.

@login_required(login_url='login')
def dashboard(request):
    jobs = JobApplication.objects.filter(user = request.user)
    return render(request,'dashboard.html',{'jobs': jobs})

@login_required(login_url='login')
def add_job(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.save()

            messages.success(request,"Job Application Added Successfully..!")
            return redirect('dashboard')
    else:
        form = JobApplicationForm()

    return render(request,'add_job.html',{'form':form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request,username=username,password=password)

        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
            return render(request,'login.html',{'error':'Invalid Username Or Password..!'})
    
    return render(request,'login.html')


def register(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username = username).exists():
            messages.error(request,"Username Already Exists")
            return redirect("register")
        
        user = User.objects.create_user(
            username = username,
            password = password
        )
        user.save()

        messages.success(request,"Registered successfully..! Please Login")
        return redirect("login")
    
    return render(request,"register.html")
    


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.cache import cache_control, never_cache
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Student

# Create your views here.
def register_user(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    email = request.POST.get('email')
    password = request.POST.get('password')

    if User.objects.filter(username=username).exists():
      messages.error(request, "Username alreadyy exist")
      return redirect('register')
    user = User.objects.create_user(username, email, password)
    user.save()
    messages.success(request, 'Account created successfully!')
    return redirect('login')
  return render(request, 'register.html')

def login_user(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')

    user = authenticate(request, username=username, password=password)
    if user is not None:
      login(request, user)
      return redirect('dashboard')
    else:
      messages.error(request, 'Invalid username or password!')
      return redirect('login')
  return render(request, 'login.html')
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
@login_required(login_url='login')
def dashboard(request):
  students = Student.objects.all()
  return render(request, 'dashboard.html', {'students': students})

def logout_user(request):
  logout(request)
  return redirect('login')

def exam_register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        course = request.POST.get('course')
        Student.objects.create(name=name, email=email, course=course)
        messages.success(request, 'छात्र का रजिस्ट्रेशन सफल रहा!')
        return redirect('exam_register')

    students = Student.objects.all()
    return render(request, 'exam_register.html', {'students': students})
  
def about(request):
  return render(request, 'about.html', {'student': students})


def home(request):
  return render(request, 'index.html')
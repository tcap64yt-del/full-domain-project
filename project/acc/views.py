from django.shortcuts import render,redirect
from django.views.decorators.cache import never_cache
from django.db.models import Q
from  .models import userinfo
from django.contrib import messages
from django.contrib.auth.hashers import make_password,check_password
import re
# Create your views here.

@never_cache
def signup(request):
    if 'user_id'in request.session:
        return redirect('home')
    
 
    if request.method =="POST":
        user = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if not user or not email or not password:
            return render(request, "signup.html", {"error_everything": "All fields are required", 'username': user, 'email': email})
        
        if not re.match(r'^[A-Za-z]+$', user):
            return render(request, 'signup.html', {'not_letters': 'Username must contain only letters', 'username': user, 'email': email })
        if len(password) < 8:
            return render(request, 'signup.html', {'pass_error': 'Password must be at least 8 characters', 'username': user,'email': email})
        
        if not re.match(r'^[\w\.-]+@[\w\.-]+\.com$', email):
             return render(request, 'signup.html', {'email_error': 'Enter a valid .com email', 'username': user,'email': email})

        if userinfo.objects.filter(Q(username=user)|Q(email=email)).exists():
            return render(request,'signup.html',{'error':'already exists'})
        
        userinfo.objects.create(
            username=user,
            email=email,
            password=make_password(password)
        )
        messages.success(request,'account created now you can login')
        return redirect('login')

    return render(request, "signup.html")

@never_cache
def login(request):
       if 'user_id'in request.session:
        return redirect('home')
    
       if request.method=="POST":
           username=request.POST.get('username')
           password=request.POST.get('password')

           user=userinfo.objects.filter(username=username).first()

           if user and check_password(password,user.password):
               request.session['user_id']=user.id
               return redirect('home')
           else:
               return render(request,'login.html',{"error":'wrong username or password'})
       return render(request,"login.html")

@never_cache
def index(request):
    user_id=request.session.get('user_id')
    if 'user_id'not in request.session:
        return redirect('login')
    
    u=userinfo.objects.get(id=user_id)
  
    return render(request,"index.html",{"u":u})
    
def logout(request):
    request.session.flush()
    return redirect('login')




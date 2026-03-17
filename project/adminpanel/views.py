from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login,logout
# Create your views here.
from acc.models import userinfo
from django.db.models import Q
import re
from django.contrib.auth.hashers import make_password,check_password
@never_cache
def admin_login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request,username=username,password=password)

        if user is not None and user.is_superuser:
            login(request,user)
            return redirect('admin_dashboard')
        else:
            return render(request,'admin/admin_login.html',{'error':'wrong pass and super name'})
        
    return render(request,'admin/admin_login.html')


@login_required     
@never_cache
def admin_dashboard(request): 
    
    if not request.user.is_authenticated or  not request.user.is_superuser:
        return redirect('admin_login')
    
    return render(request,'admin/admin_dashboard.html')

@login_required
@never_cache
def userinfo_show(request):
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('admin_login')

    query = request.GET.get("q")
    users = userinfo.objects.all()

    if query:
        users = users.filter(
            Q(username__icontains=query))
    info = {
        "users": users,
        "query": query,
    }

    return render(request, "admin/userinfo.html", info)

@login_required
@never_cache
def editform(request,pk):
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('admin_login')
    user=get_object_or_404(userinfo,id=pk)  
    if request.method=="POST":
        newname=request.POST.get('username')
        newemail=request.POST.get('email')
        user.username=newname
        user.email=newemail
        user.save()
        
        return redirect('userinfo_show')

    return render (request,'admin/edit_form.html',{'uservalue':user})


@login_required
@never_cache
def add(request):
        if not request.user.is_authenticated or not request.user.is_superuser:
             return redirect('admin_login')
        
        if request.method=='POST':
            username=request.POST.get('username')
            email=request.POST.get('email')
            password=request.POST.get("password")
            work=request.POST.get("work")

            if not username or not email or not password:
                return render(request,'admin/add.html',{"error_everything": "All fields are required", 'username': username, 'email': email})
            
            if not re.match(r'^[A-Za-z]+$', username):
                return render(request, 'admin/add.html', {'not_letters': 'Username must contain only letters', 'username': username, 'email': email })
            if len(password) < 8:
                return render(request, 'admin/add.html', {'pass_error': 'Password must be at least 8 characters', 'username': username,'email': email})
            
            if not re.match(r'^[\w\.-]+@[\w\.-]+\.com$', email):
                return render(request, 'admin/add.html', {'email_error': 'Enter a valid .com email', 'username': username,'email': email})

            if userinfo.objects.filter(Q(username=username)|Q(email=email)).exists():
                return render(request,'admin/add.html',{'error':'already exists'})

            userinfo.objects.create(
                username=username,
                email=email,
                password=make_password(password)
            )
            if work=='save':
                return redirect("userinfo_show")
            elif work=='save_add_new':
                return redirect (add)
            
        return render(request,'admin/add.html')

def admin_logout(request):
    logout(request)
    return redirect('admin_login')


def delete(request,d):
    userinfo.objects.get(id=d).delete()
    return redirect('userinfo_show')


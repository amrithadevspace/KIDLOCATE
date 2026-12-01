from django.shortcuts import render
from user.models import User
from login.models import Login

# Create your views here.


def user(request):
    if request.method=="POST":
        obj=User()
        obj.full_name=request.POST.get("name")
        obj.gender=request.POST.get("gender")
        obj.date_of_birth=request.POST.get("date")
        obj.email_id=request.POST.get("id")
        obj.phone_no=request.POST.get("phone")
        obj.district=request.POST.get("dis")
        obj.address=request.POST.get("address")
        obj.username=request.POST.get("user")
        obj.password=request.POST.get("pass")
        obj.save()

        k=Login()
        k.username=obj.username
        k.password=obj.password
        k.u_id=obj.user_id
        k.type='user'
        k.save()

    return render(request,'user/user register.html')

def view_user(request):
    obj=User.objects.all()
    context={
        "aa":obj
    }
    return render(request,'user/view user.html',context)

def view_user2(request):
    obj=User.objects.all()
    context={
        "aa":obj
    }
    return render(request,'user/view user2.html',context)



from django.shortcuts import render
from login.models import Login
from django.http import HttpResponseRedirect

# Create your views here.


def login(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password= request.POST.get("password")
        obj = Login.objects.filter(username=username,password=password)
        tp=""
        for ob in obj:
            tp = ob.type
            uid = ob.u_id
        if tp=="admin":
            request.session["u_id"]=uid
            return HttpResponseRedirect('/temp/admin/')
        elif tp=="user":
            request.session["u_id"]=uid
            return HttpResponseRedirect('/temp/user/')
        elif tp =="police":
            request.session["u_id"]=uid
            return HttpResponseRedirect('/temp/police/')
        else:
            msg = "username or password incorrect.....PLEASE TRY AGAIN....."
            context = {
                'msg': msg
            }
            return render(request,'login/login.html',context)
    return render(request,'login/login.html')
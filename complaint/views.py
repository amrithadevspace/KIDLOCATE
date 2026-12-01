from django.shortcuts import render
from complaint.models import Complaint
import datetime

# Create your views here.
def complaint(request):
    ss=request.session['u_id']
    if request.method=='POST':
        obj=Complaint()
        obj.user_id=ss
        obj.date= datetime.datetime.today()
        obj.complaint=request.POST.get("complaint")
        obj.reply='pending'
        obj.save()
    return render(request,'complaint/post complaint.html')

def view_complaint1(request):
    obj=Complaint.objects.all()
    context={
        "aa":obj
    }
    return render(request,'complaint/view_complaint1.html',context)
def view_complaint2(request):
    obj=Complaint.objects.all()
    context={
        "aa":obj
    }
    return render(request,'complaint/view_complaint2.html',context)

def reply(request,idd):
    if request.method=="POST":
        obj=Complaint.objects.get(complaint_id=idd)
        obj.reply=request.POST.get('repl')
        obj.save()
    return render(request,'complaint/post reply.html')

def view_reply(request,):
    obj=Complaint.objects.all()
    context={
        "aa":obj
    }
    return render(request,'complaint/view reply.html',context)
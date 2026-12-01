from django.shortcuts import render
from emergency_no.models import EmergencyNo
import datetime

# Create your views here.

def emergency_no(request):
    if request.method == 'POST':
        obj=EmergencyNo()
        obj.emergency_no= request.POST.get("emergency")
        obj.service=request.POST.get("service")
        obj.save()
    return render(request,'emergency_no/post emergency.html')

def view_emergency_no(request):
    obj=EmergencyNo.objects.all()
    context={
        "aa":obj
    }
    return render(request,'emergency_no/view emergency.html',context)

def view_emergency_no2(request):
    obj=EmergencyNo.objects.all()
    context={
        "aa":obj
    }
    return render(request,'emergency_no/view emergency2.html',context)
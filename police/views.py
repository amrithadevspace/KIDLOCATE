from django.shortcuts import render
from police.models import Police
from login.models import Login
# Create your views here.

def police(request):
   if request.method == 'POST':
      obj=Police()
      obj.status='pending'
      obj.station_name=request.POST.get("name")
      obj.stationid_no=request.POST.get("id")
      obj.email=request.POST.get("mail")
      obj.phone=request.POST.get("phone")
      obj.district=request.POST.get("dis")
      obj.city=request.POST.get("loc")
      obj.address=request.POST.get("adre")
      obj.username=request.POST.get("user")
      obj.password=request.POST.get("pass")
      obj.save()


      k= Login()
      k.username=obj.username
      k.password=obj.password
      k.type="police"
      k.u_id=obj.police_id
      k.save()
   return render(request,'police/police register.html')

def manage_police(request):
   obj=Police.objects.all()
   context={
      "aa":obj
   }
   return render(request,'police/manage police.html',context)

def accept(request,idd):
   obj=Police.objects.get(police_id=idd)
   obj.status="accepted"
   obj.save()
   return manage_police(request)

def reject(request,idd):
   obj=Police.objects.get(police_id=idd)
   obj.status="rejected"
   obj.save()
   return manage_police(request)
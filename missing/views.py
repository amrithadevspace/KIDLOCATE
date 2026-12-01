from django.shortcuts import render
from missing.models import Missing
import datetime
from django.core.files.storage import FileSystemStorage
# Create your views here.

def missing(request):
   if request.method == 'POST':
      obj=Missing()
      obj.status='pending'
      obj.date=datetime.datetime.today()
      obj.address=request.POST.get("Address")
      obj.age=request.POST.get("age")
      obj.contact_no=request.POST.get("contact")
      obj.district=request.POST.get("district")
      obj.dress_discription=request.POST.get("discription")
      obj.guardian_name=request.POST.get("guardian")
      obj.missing_date=request.POST.get("date")
      obj.missing_place=request.POST.get("place")
      obj.missing_name=request.POST.get("name")
      obj.discription=request.POST.get("discription")
      # obj.photo=request.POST.get("photo")
      myfile=request.FILES['photo']
      fs=FileSystemStorage()
      filename=fs.save(myfile.name,myfile)
      obj.photo=myfile.name
      obj.physical=request.POST.get("mark")
      obj.gender = request.POST.get("Gender")
      obj.save()




   return render(request,'missing/post missing.html')

def view_missing(request):
   obj=Missing.objects.all()
   context={
      "aa":obj
   }
   return render(request,'missing/view missing.html',context)

def view_missing2(request):
   obj=Missing.objects.all()
   context={
      "aa":obj
   }
   return render(request,'missing/view missing2.html',context)

def view_missing3(request):
   obj=Missing.objects.all()
   context={
      "aa":obj
   }
   return render(request,'missing/view missing3.html',context)

def manage_missing(request):
   obj=Missing.objects.all()
   context={
      "aa":obj
   }

   return render(request,'missing/manage missing.html',context)

def accept(request,idd):
   obj=Missing.objects.get(missing_id=idd)
   obj.status="accepted"
   obj.save()
   return manage_missing(request)

def reject(request,idd):
   obj=Missing.objects.get(missing_id=idd)
   obj.status="rejected"
   obj.save()
   return manage_missing(request)

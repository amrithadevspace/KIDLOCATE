from django.shortcuts import render
from awairness.models import Awairness
import datetime

# Create your views here.
def awairness(request):
    ss=request.session['u_id']

    if request.method=='POST':
        obj=Awairness()
        obj.police_id=ss
        obj.awairness=request.POST.get("awairness")
        obj.date = datetime.datetime.today()
        obj.save()

    return render(request,'awairness/post awairness.html')
def view_awairness(request):
    obj= Awairness.objects.all()
    context={
        "aa":obj
    }
    return render(request,'awairness/view awairness.html',context)

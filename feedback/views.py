from django.shortcuts import render
from feedback.models import Feedback

# Create your views here.

def feedback(request):
    ss = request.session['u_id']
    if request.method == 'POST':
        obj=Feedback()
        obj.user_id=ss
        obj.feedback=request.POST.get("feedback")
        obj.save()
    return render(request,'feedback/post feedback.html')

def view_feedback(request):
    obj=Feedback.objects.all()
    context={
        "aa":obj
    }
    return render(request,'feedback/view feedback.html',context)


def view_feedback2(request):
    obj=Feedback.objects.all()
    context={
         "aa":obj
     }
    return render(request,'feedback/view feedback2.html',context)
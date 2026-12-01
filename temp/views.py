from django.shortcuts import render

# Create your views here.
def main(request):
    return render(request,'temp/main.html')
def admin(request):
    return render(request,'temp/admin.html')
def police(request):
    return render(request,'temp/police.html')
def user(request):
    return render(request,'temp/user.html')

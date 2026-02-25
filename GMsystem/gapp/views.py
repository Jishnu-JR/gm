from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
from django.contrib import messages


# Create your views here.


def home(request):
	return render(request,'home.html')

def complaintpage(request):
    departments = Departments.objects.all()

    if request.method == 'POST':
        name = request.POST.get('gname')
        sem = request.POST.get('gsem')
        dept = request.POST.get('gdept')
        compt = request.POST.get('gcompt')  # ⚠ fixed name

        if name and sem and dept and compt:
            ComplaintData.objects.create(
                gname=name,
                gsem=sem,
                gdept=dept,
                gcmpt=compt,
                gstatus="Pending"
            )
            messages.success(request,"Your complaint is registered please visit status section to know status...")
            return redirect('complaintpage')  

    return render(request, 'complaintpage.html', {'department': departments})

def statuspage(request):
    complaints = ComplaintData.objects.all().order_by('-gdate')
    return render(request, 'statuspage.html', {'complaints': complaints})
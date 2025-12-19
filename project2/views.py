from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from contact.models import Service
from fillform.models import Registerform

def homepage(request):
    return render(request, 'home.html')
def data(request):
    services = Service.objects.all()
    data1={
        'services': services
    }
    return render(request, 'data.html',data1)
def FormData(request):
    form = Registerform.objects.all()
    datas={
        'formdata': form
    }
    print (datas)
    return render(request, 'Table.html',datas)
def Registerform_view(request):
    if request.method == 'POST':
        fname= (request.POST['fname'])
        lname= (request.POST['lname'])
        email= (request.POST['email'])

        form = Registerform(fname=fname,lname=lname,email=email)
        form.save()
        #return HttpResponseRedirect('/?result=succesfull')
        return render(request,'Registers.html')
# Create your views here.
def Registers(request):
    return render(request,'Registers.html')
def table(request):
    return render(request,'table.html')

from django.http import HttpResponse
# from django.shortcuts import render
# from contact.models import Service

# def homepage(request):
#     return render(request, 'home.html')
# def data(request):
#     services = Service.objects.all()
#     data1={
#         'services': services
#     }
#     return render(request, 'data.html',data1)
# def Registerform(request):
#     if request.method == 'POST':
#         fname= (request.POST['fname'])
#         lname= (request.POST['lname'])
#         email= (request.POST['email'])

#         form = Registerform(fname=fname ,lname=lname,email=email)
#         form.save()

#     return render(request, 'Registerform.html')
# # Create your views here.

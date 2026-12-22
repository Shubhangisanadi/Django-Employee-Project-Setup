from django.http import HttpResponse
from django.http import HttpResponse

def home(request):
    return HttpResponse("welcome to the company")

def company(request):
#    return HttpResponse  karna hota hai
    return HttpResponse("tcs is hiring")

def department(request):
    return HttpResponse("which departme we choose")




from django.http import HttpResponse

def index(request):
    return HttpResponse("Basic status request response will go here.")

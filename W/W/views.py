from django.http import HttpResponse

def aboutus(request):
    return HttpResponse("About Us") 

def Course(request):
    return HttpResponse("Course we have")

def courseDetails(request,courseid):
    return HttpResponse(courseid)


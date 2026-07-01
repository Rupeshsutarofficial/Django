from django.http import HttpResponse

def about(request):
    return HttpResponse("About Page")
def aboutDetails(request , id):
    return HttpResponse(f"About Page {id}")
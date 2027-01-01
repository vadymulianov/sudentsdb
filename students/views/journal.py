from django.http import HttpResponse


def journal(request):
    return HttpResponse('<h1>Journal Form</h1>')

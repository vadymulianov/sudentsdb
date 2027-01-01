from django.conf import settings

def student_proc(request):
    return {'PORTAL_URL': settings.PORTAL_URL}
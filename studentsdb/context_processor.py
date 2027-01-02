from django.conf import settings

# def student_proc(request):
#    return {'PORTAL_URL': settings.PORTAL_URL}

def custom_context_processor(request):
    return {
        'host': f'{request.scheme}://{request.get_host()}/'
    }

# def django_context_processor(request):
#    return {
#        'host': request.build_absolute_uri('/')
#    }


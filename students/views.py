from django.shortcuts import render
from django.http import HttpResponse


# View for Students
def students_list(request):
    students = ({
                    'id': 1,
                    'first_name': 'Тарас',
                    'last_name': 'Шевченко',
                    'ticket': 235,
                    'image': 'img/student_1.jpg'
                }, {
                    'id': 2,
                    'first_name': 'Іван',
                    'last_name': 'Франко',
                    'ticket': 236,
                    'image': 'img/student_2.jpg'
                },
                {
                    'id': 3,
                    'first_name': 'Леся',
                    'last_name': 'Українка',
                    'ticket': 237,
                    'image': 'img/student_3.jpg'
                }
    )

    return render(request, 'students/students_list.html', {'students': students})


def students_add(request):
    return HttpResponse('<h1>Student Add Form</h1>')


def students_edit(request, sid):
    return HttpResponse('<h1>Edit Student %s</h1>' % sid)


def students_delete(request, sid):
    return HttpResponse('<h1>Delete Student %s</h1>' % sid)


# View for Groups
def groups_list(request):
    groups = (
        {
            'id': 1,
            'name': 'МтМ - 21',
            'leader': {'id': 1, 'name': 'Шевченко Тарас'},
        },
        {
            'id': 2,
            'name': 'МтМ - 22',
            'leader': {'id': 2, 'name': 'Франко Іван'}
        },
    )
    return render(request, 'groups/groups_list.html', {'groups': groups})


def groups_add(request):
    return HttpResponse('<h1>Group Add Form</h1>')


def groups_edit(request, gid):
    return HttpResponse('<h1>Edit Group %s</h1>' % gid)


def groups_delete(request, gid):
    return HttpResponse('<h1>Delete Group %s</h1>' % gid)

def journal(request):
    return HttpResponse('<h1>Journal Form</h1>')

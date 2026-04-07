import datetime

from django.shortcuts import render
from django.views.generic import View
from .models import AttendanceLog

# Create your views here.
class HomeView(View):
    def get(self, request):
        return render(request, "home.html",{'message':''})

    def post(self, request):
        student_name = request.POST.get('sname').strip()
        course = request.POST.get('course').strip()
        attendance_date = request.POST.get('date').strip()

        try:
            attendance_date = datetime.datetime.strptime(attendance_date, '%Y-%m-%d').date()
        except ValueError:
            return render(request, "home.html",{'message': 'ERROR. TRY AGAIN'})


        AttendanceLog.objects.create(student_name=student_name, course=course, attendance_date=attendance_date)

        return render(request, "home.html",{'message':'Attendance added successfully'})


class AttendanceLogView(View):
    def get(self, request):
        attendance_all = AttendanceLog.objects.all()
        return render(request, "log.html",{'attendance_all':attendance_all})

    def post(self, request):
        student_name = request.POST.get('sname')
        course = request.POST.get('course')
        attendance_date = request.POST.get('date')


        attendance_all = AttendanceLog.objects.all()

        if attendance_date:
            attendance_all = attendance_all.filter(attendance_date = attendance_date)
        return render(request, "log.html",{'attendance_all':attendance_all})


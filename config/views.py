from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def index(request):
    query = request.GET.get("student_no", "")
    student = find_student(STUDENTS, query) if query else None
    message = ""
    if not query:
        message = "Öğrenci numarası giriniz."
    elif student is None:
        message = "Öğrenci bulunamadı."
    return render(request, "index.html", {"student": student, "message": message})

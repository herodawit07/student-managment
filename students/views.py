from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Home Page: latest students
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

# CRUD
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, 'student_detail.html', {'student': student})

def student_create(request):
    if request.method == "POST":
        name = request.POST.get('name')
        student_id = request.POST.get('student_id')
        year = request.POST.get('year')
        department = request.POST.get('department')
        semester = request.POST.get('semester')
        Student.objects.create(
            name=name,
            student_id=student_id,
            year=year,
            department=department,
            semester=semester
        )
        return redirect('student_list')
    return render(request, 'student_create.html')

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST.get('name', student.name)
        student.student_id = request.POST.get('student_id', student.student_id)
        student.year = request.POST.get('year', student.year)
        student.department = request.POST.get('department', student.department)
        student.semester = request.POST.get('semester', student.semester)
        student.save()
        return redirect('student_list')
    return render(request, 'student_create.html', {'student': student})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')
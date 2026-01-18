from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Course, Announcement
from .forms import StudentForm, CourseForm
from django.contrib.auth.models import User
from .forms import AnnouncementForm
from django.contrib.auth.decorators import login_required



# Home page
def home(request):
    return render(request, 'accadease_app/home.html')

def announcement_list(request):
    announcements = Announcement.objects.all()
    return render(request, 'accadease_app/announcement_list.html', {'announcements': announcements})


# Students CRUD
def student_list(request):
    students = Student.objects.all()
    return render(request, 'accadease_app/student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = StudentForm()
    return render(request, 'accadease_app/student_form.html', {'form': form, 'title': 'Add Student'})

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = StudentForm(instance=student)
    return render(request, 'accadease_app/student_form.html', {'form': form, 'title': 'Edit Student'})

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('students')
    return render(request, 'accadease_app/student_confirm_delete.html', {'student': student})

# Courses CRUD
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'accadease_app/course_list.html', {'courses': courses})

def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('courses')
    else:
        form = CourseForm()
    return render(request, 'accadease_app/course_form.html', {'form': form, 'title': 'Add Course'})

def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('courses')
    else:
        form = CourseForm(instance=course)
    return render(request, 'accadease_app/course_form.html', {'form': form, 'title': 'Edit Course'})

def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        return redirect('courses')
    return render(request, 'accadease_app/course_confirm_delete.html', {'course': course})

def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_users = User.objects.filter(is_active=True).count()  # active users

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_users': total_users,
    }
    return render(request, 'accadease_app/dashboard.html', context)

def add_announcement(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('announcement_list')
    else:
        form = AnnouncementForm()
    return render(request, 'accadease_app/announcement_form.html', {'form': form, 'title': 'Add Announcement'})

@login_required
def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_users = User.objects.filter(is_active=True).count()  # active users

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_users': total_users,
    }
    return render(request, 'accadease_app/dashboard.html', context)


@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'accadease_app/student_list.html', {'students': students})

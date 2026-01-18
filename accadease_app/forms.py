from django import forms
from .models import Student, Course
from .models import Announcement

# StudentForm
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'course']  # adjust ayon sa Student model mo

# CourseForm
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['code', 'name', 'description']  # adjust ayon sa Course model mo

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['title', 'message',]

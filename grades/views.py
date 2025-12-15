from django.shortcuts import render, redirect
from .models import Student, Mark
from .forms import MarkForm, StudentFilterForm
from django.contrib.auth.decorators import login_required

@login_required
def student_list(request):
    form = StudentFilterForm(request.GET or None)
    students = Student.objects.all()
    if form.is_valid():
        grade = form.cleaned_data.get("grade")
        students = students.filter(grade=grade)
    return render(request, "grades/student_list.html", {"students": students, "form": form})

@login_required
def enter_marks(request, student_id):
    student = Student.objects.get(id=student_id)
    if request.method == "POST":
        form = MarkForm(request.POST)
        if form.is_valid():
            mark = form.save(commit=False)
            mark.entered_by = request.user
            mark.save()
            return redirect("student_list")
    else:
        form = MarkForm(initial={"student": student})
    return render(request, "grades/enter_marks.html", {"form": form, "student": student})

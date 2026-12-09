from django.shortcuts import get_object_or_404, redirect, render
from .models import Student


def home(request):
    students = Student.objects.all()
    edit_id = request.GET.get("edit")
    edit_student = None
    if edit_id:
        edit_student = get_object_or_404(Student, id=edit_id)
    return render(
        request,
        "index.html",
        {"students": students, "edit_student": edit_student},
    )


def add(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        if name and email:
            Student.objects.create(name=name, email=email)
    return redirect("home")


def update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST.get("name", "").strip()
        student.email = request.POST.get("email", "").strip()
        student.save()
    return redirect("home")


def delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
    return redirect("home")

# Create your views here.

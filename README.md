# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date: 09-12-2026
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM

studentapp/models.py

```
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name

```

studentapp/views.py

```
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

```

studentapp/urls.py

```
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("add/", views.add, name="add"),
    path("update/<int:id>/", views.update, name="update"),
    path("delete/<int:id>/", views.delete, name="delete"),
]
```

crudproj/urls.py

```
from django.contrib import admin
from django.urls import include,path

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("studentapp.urls")),
]

```

index.html 

```
<!DOCTYPE html>
<html>
<head>
    <title>Student Records</title>
</head>
<body>

    <h2>Student Records</h2>

    <!-- Add Student Form -->
    <h3>Add Student</h3>
    <form method="POST" action="{% url 'add' %}">
        {% csrf_token %}
        Name: <input type="text" name="name" required>
        Email: <input type="email" name="email" required>
        <button type="submit">Add Student</button>
    </form>

    <!-- Update Student Form (shows when Edit is clicked) -->
    {% if edit_student %}
    <h3>Update Student</h3>
    <form method="POST" action="{% url 'update' edit_student.id %}">
        {% csrf_token %}
        Name: <input type="text" name="name" value="{{ edit_student.name }}" required>
        Email: <input type="email" name="email" value="{{ edit_student.email }}" required>
        <button type="submit">Update</button>
        <a href="{% url 'home' %}">Cancel</a>
    </form>
    {% endif %}

    <br>

    <!-- View Student Records Table -->
    <table border="1" cellpadding="8" cellspacing="0">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Email</th>
            <th>Actions</th>
        </tr>
        {% for student in students %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.email }}</td>
            <td>
                <a href="/?edit={{ student.id }}">Edit</a> |
                <form method="POST" action="{% url 'delete' student.id %}" style="display:inline;">
                    {% csrf_token %}
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
        {% empty %}
        <tr>
            <td colspan="4">No student records found.</td>
        </tr>
        {% endfor %}
    </table>

</body>
</html>
```




## OUTPUT
Webpage:

![alt text](image-4.png)

![alt text](image-3.png)

Server Page: 

<img width="1433" height="720" alt="Screenshot 2026-12-09 172154" src="https://github.com/user-attachments/assets/75b6db3a-f3d9-4c97-8846-94a27ecc0541" />



## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.



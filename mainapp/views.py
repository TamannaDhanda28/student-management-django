from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    students = Student.objects.all()
    error = None

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = request.POST.get("age")
        course = request.POST.get("course")

        if not name or not email or not age or not course:
            error = "All fields are required"
        elif Student.objects.filter(email=email).exists():
            error = "This email already exists"
        else:
            Student.objects.create(
                name=name,
                email=email,
                age=age,
                course=course
            )

    return render(request, "home.html", {
        "students": students,
        "error": error
    })


#  ABOUT VIEW (THIS WAS MISSING)
def about(request):
    return render(request, "about.html")


#  UPDATE
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.age = request.POST.get("age")
        student.course = request.POST.get("course")
        student.save()
        return redirect('/')

    return render(request, "update.html", {"student": student})


#  DELETE
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('/')

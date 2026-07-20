from django.shortcuts import render, get_object_or_404 , redirect
from .models import Student
from student_management.ai_model import predict_result
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    return render(request, "home.html")

@login_required
def add_student(request):

    if request.method == "POST":

        name = request.POST["name"]
        maths = request.POST["maths"]
        science = request.POST["science"]
        english = request.POST["english"]

        Student.objects.create(
            name=name,
            maths=maths,
            science=science,
            english=english
        )

        return render(request, "add_student.html", {
            "message": "Student added successfully!"
        })

    return render(request, "add_student.html")

@login_required
def view_students(request):

    search = request.GET.get("search")

    if search:
        students = Student.objects.filter(name__icontains=search)
    else:
        students = Student.objects.all()

    for student in students:
        student.ai_result = predict_result(
            student.maths,
            student.science,
            student.english
        )
    pass_count = 0
    fail_count = 0

    for student in students:

        if student.ai_result == "Pass":
            pass_count += 1

        else:
            fail_count += 1

    total_students = students.count()

    total_marks = 0

    for student in students:
        total_marks += (
            student.maths +
            student.science +
            student.english
        )

    if total_students > 0:
        average_marks = round(total_marks / (total_students * 3), 2)
    else:
        average_marks = 0

    pass_count = 0
    fail_count = 0

    for student in students:
        if student.ai_result == "Pass":
            pass_count += 1
        else:
            fail_count += 1

    return render(request, "view_students.html", {
        "students": students,
        "total_students": total_students,
        "average_marks": average_marks,
        "pass_count": pass_count,
        "fail_count": fail_count
    }
    )

@login_required
def update_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.name = request.POST["name"]
        student.maths = request.POST["maths"]
        student.science = request.POST["science"]
        student.english = request.POST["english"]

        student.save()

        return render(request, "view_students.html", {

            "students": students,

            "total_students": total_students,

            "average_marks": average_marks,

            "pass_count": pass_count,

            "fail_count": fail_count,

        })

    return render(request, "update_student.html", {
        "student": student
    })

@login_required
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    student.delete()

    return redirect("/view")

@login_required 
def ai_report(request, id):

    student = Student.objects.get(id=id)

    result = predict_result(
        student.maths,
        student.science,
        student.english
    )

    total = (
        student.maths +
        student.science +
        student.english
    )

    average = round(total / 3, 2)

    if average >= 90:
        performance = "Excellent ⭐⭐⭐⭐⭐"
    elif average >= 75:
        performance = "Good ⭐⭐⭐⭐"
    elif average >= 60:
        performance = "Average ⭐⭐⭐"
    else:
        performance = "Needs Improvement"

    return render(request, "ai_report.html", {
        "student": student,
        "result": result,
        "average": average,
        "performance": performance
    })
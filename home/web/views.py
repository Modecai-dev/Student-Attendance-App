from django.shortcuts import render,redirect
from .models import Student

# Create your views here.
def homePage(request):
    all_students = Student.objects.all()

    context = {
        "students": all_students
    }
    return render(request, 'index.html', context)


def addPage(request):
    if request.method == 'POST':
        body = request.POST
        sent_student = body.get("name")
        sent_student_id = body.get("student_id")
        sent_date = body.get("date")
        sent_is_present = body.get("is_present")

        student = Student(
            student = sent_student,
            student_id = sent_student_id,
            date = sent_date,
            is_present = sent_is_present
        )
        student.save()
        return redirect("/")

    return render(request, 'add.html')


def viewPage(request, student_id):
    selected_student = Student.objects.get(id=student_id)
    context = {
        "student": selected_student
    }

    return render(request, 'view.html', context)


def editPage(request, student_id):
    selected_student = Student.objects.get(id=student_id)
    if request.method == "POST":
        body = request.POST
        sent_student = body.get("name")
        sent_student_id = body.get("student_id")
        sent_date = body.get("date")
        sent_is_present = body.get("is_present")
        selected_student.student = sent_student
        selected_student.student_id = sent_student_id
        selected_student.date = sent_date
        selected_student.is_present = sent_is_present
        selected_student.save()
        return redirect('/')
    
    context = {
        "student": selected_student
    }

    return render(request, 'edit.html', context)


def deletePage(request, student_id):
    selected_student = Student.objects.get(id=student_id)
    if request.method == 'POST':
        selected_student.delete()
        return redirect('/')
    
    context = {
        'student': selected_student
    }

    return render(request, 'delete.html', context)

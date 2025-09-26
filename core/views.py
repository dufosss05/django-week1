from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def about(request):
    return render(request, "about.html", {
        "name": "Your Name",
        "student_id": "Your Student ID"
    })

from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views import View

from .models import Students, Contact
from .forms import ContactForm

# Redirect
def welcome(request):
    return redirect("home")


# Home Page (Display first student)
def home(request):
    data = Students.objects.get(id=1)

    return render(request, "home.html", {
        "students": data,
        "name": "Badri_Dahal",
        "course": "Django",
        "semester": "4th",
        "enrolled": True,
        "college": "Texas College"
    })


# Home with Dynamic URL
def home_with_dynamicURL(request, id):
    data = Students.objects.get(id=id)

    return render(request, "home.html", {
        "students": data
    })


# About
def about(request):
    return render(request, "about.html")


# Contact Form
def contact(request):

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            # Using ModelForm
            form.save()

            return render(
                request,
                "contact.html",
                {
                    "form": ContactForm(),
                    "success": True
                }
            )

    else:
        form = ContactForm()

    return render(
        request,
        "contact.html",
        {
            "form": form
        }
    )


# Show All Students
def student(request):
    data = Students.objects.all()

    return render(request, "students.html", {
        "students": data
    })


# Student by ID and Name (Old Function)
def student_detail(request, id, name):
    return HttpResponse(f"Student ID: {id}, Name: {name}")


# Search
def search(request):
    name = request.GET.get("name")
    return HttpResponse(f"Search name: {name}")


# Function Based Login
def randomapi(request):

    if request.method == "POST":
        username = request.POST.get("username")
        return HttpResponse(f"Welcome {username}")

    return render(request, "login.html")


# Class Based Login View
class LoginView(View):

    def get(self, request):
        return render(request, "login.html")

    def post(self, request):
        username = request.POST.get("username")
        return HttpResponse(f"Welcome {username} (CBV)")


    
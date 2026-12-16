from django.shortcuts import render, redirect
from django.contrib import messages
from .models import PortfolioContent, Service, Project

def home(request):
    content = PortfolioContent.objects.first()
    if content is None:
        content = PortfolioContent.objects.create()
    return render(request, "portfolio/home.html", {
        "content": content,
        "services": Service.objects.all(),
        "projects": Project.objects.filter(featured=True),
    })

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if name and email and message:
            messages.success(request, "Thank you for reaching out. Please email us directly for a quicker response.")
        else:
            messages.error(request, "Please complete all fields.")
    return redirect("home")

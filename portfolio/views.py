from urllib.parse import urlsplit

from django.shortcuts import render
from .models import Project


def home(request):
    projects = Project.objects.all().order_by("-pk")
    for project in projects:
        project_url = urlsplit(project.url)
        if project_url.netloc.lower() == "github.com" and (
            project_url.path.rstrip("/") == "/yonathanmuset"
            or project_url.path.startswith(
                "/yonathanmuset/repositorio-con-django-"
            )
        ):
            project.display_url = "https://github.com/yonathanmuset"
        else:
            project.display_url = project.url

    context = {
        "projects": projects,
    }
    return render(request, "home.html", context)

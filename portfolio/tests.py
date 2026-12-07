from django.test import TestCase
from django.urls import reverse

from .models import Project


class HomePageTests(TestCase):
    def test_home_displays_projects_and_links_to_their_urls(self):
        project = Project.objects.create(
            title="Portfolio demo",
            description="A Django portfolio project.",
            url="https://example.com/project",
        )

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, project.title)
        self.assertContains(response, project.url)
        self.assertContains(response, "portfolio/style.")
        self.assertContains(response, "portfolio/main.")
        page = response.content
        link_start = page.index(f'<a href="{project.url}"'.encode())
        description_position = page.index(project.description.encode(), link_start)
        link_end = page.index(b"</a>", link_start)
        self.assertLess(link_start, description_position)
        self.assertLess(description_position, link_end)

    def test_home_excludes_blog_and_promotes_full_stack_profile(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Aún no hay proyectos publicados.")
        self.assertContains(response, "Desarrollador Full-Stack")
        self.assertContains(
            response, "&copy; 2026 Yonathan Muset · Desarrollador Full-Stack"
        )
        self.assertContains(response, "Bases de Datos Relacionales")
        self.assertContains(response, "Programación Orientada a Objetos")
        self.assertContains(response, "Sistemas Operativos")
        self.assertContains(response, "<p>INCES <span>· 2026</span></p>", count=3)
        self.assertContains(response, "Formación académica")
        self.assertNotContains(response, "Blog")
        self.assertNotContains(response, "Artículos")
        self.assertNotContains(response, "Lógica de Programación")
        self.assertNotContains(response, "Arquitectura del Computador")
        self.assertNotContains(response, "Matemática Básica")
        self.assertContains(
            response,
            'href="https://github.com/yonathanmuset"',
            count=1,
        )
        self.assertNotContains(
            response, "github.com/yonathanmuset/repositorio-con-django-"
        )
        self.assertNotContains(response, ">GitHub</a>")

    def test_blog_routes_are_not_available(self):
        self.assertEqual(self.client.get("/blog/").status_code, 404)
        self.assertEqual(self.client.get("/blog/1/").status_code, 404)

    def test_email_links_and_visible_address_use_updated_email(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'href="mailto:yonathanmuset1998@icloud.com?subject=Contacto%20desde%20tu%20portafolio"',
        )
        self.assertContains(response, 'aria-label="Enviar correo electrónico"')
        self.assertContains(
            response, 'href="mailto:yonathanmuset1998@icloud.com"'
        )
        self.assertContains(response, "<p>yonathanmuset1998@icloud.com</p>")
        self.assertNotContains(response, "Jonathanjmuset@gmail.com")

    def test_project_card_keeps_specific_repository_url(self):
        project = Project.objects.create(
            title="GitHub project",
            description="A project with its own repository.",
            url="https://github.com/example/project-repository",
        )

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, project.url)

    def test_project_card_redirects_portfolio_repository_to_profile(self):
        Project.objects.create(
            title="Portfolio source",
            description="The portfolio repository.",
            url="https://github.com/yonathanmuset/repositorio-con-django-",
        )

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="https://github.com/yonathanmuset"')
        self.assertNotContains(
            response, "github.com/yonathanmuset/repositorio-con-django-"
        )

    def test_project_card_redirects_general_github_profile_to_profile_url(self):
        Project.objects.create(
            title="GitHub profile",
            description="A general profile link.",
            url="https://github.com/yonathanmuset?tab=repositories",
        )

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            '<a href="https://github.com/yonathanmuset" target="_blank"',
        )
        self.assertNotContains(response, "github.com/yonathanmuset?tab=repositories")

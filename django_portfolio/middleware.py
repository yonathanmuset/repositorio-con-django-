import os

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


class RequireProductionConfigurationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if settings.IS_VERCEL and not settings.DEBUG:
            if not os.environ.get("DJANGO_SECRET_KEY"):
                raise ImproperlyConfigured(
                    "Set DJANGO_SECRET_KEY in the environment."
                )
            if not settings.DATABASE_URL:
                raise ImproperlyConfigured(
                    "Set DATABASE_URL to a PostgreSQL connection URL."
                )
            if not settings.ALLOWED_HOSTS:
                raise ImproperlyConfigured(
                    "Set ALLOWED_HOSTS or VERCEL_URL in the environment."
                )
            if not settings.CLOUDINARY_ENABLED:
                raise ImproperlyConfigured(
                    "Set CLOUDINARY_URL in production to store uploaded images persistently."
                )

        return self.get_response(request)

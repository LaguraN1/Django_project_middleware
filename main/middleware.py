import time

from django.conf import settings
from django.http import HttpResponse


class MaintenanceMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if settings.IS_MAINTENANCE:

            if request.user.is_superuser:
                return self.get_response(request)

            return HttpResponse(
                "Site under maintenance",
                status=503
            )

        return self.get_response(request)


class LanguageMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        response = self.get_response(request)

        response["Content-Language"] = (
            request.headers.get(
                "Accept-Language",
                "en"
            )
        )

        return response


class PerformanceMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start = time.time()

        response = self.get_response(request)

        elapsed = (
            time.time() - start
        ) * 1000

        response[
            "X-Response-Time"
        ] = f"{elapsed:.2f}ms"

        return response
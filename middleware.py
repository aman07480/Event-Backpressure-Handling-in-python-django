from django.http import JsonResponse

class BackpressureMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        decision = should_throttle()

        if decision == "reject":
            return JsonResponse(
                {"error": "Server Busy"},
                status=429
            )

        if decision == "delay":
            import time
            time.sleep(0.5)

        return self.get_response(request)

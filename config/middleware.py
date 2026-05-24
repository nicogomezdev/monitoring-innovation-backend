import logging

logg = logging.getLogger(__name__)

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self,request):

        response = self.get_response(request)

        user = request.user

        if user.is_authenticated:
            user_info = f'{user.username} ({user.role})'
        else:
            user_info = 'anonimous'

        logg.info(
            f'{request.method}'
            f'{request.path}'
            f'{response.status_code}'
            f'{user_info}'
        )
        return response
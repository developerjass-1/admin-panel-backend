from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.services.auth_service import AuthService

class LoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        tokens = AuthService.login(email, password)
        if not tokens:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(tokens, status=status.HTTP_200_OK)

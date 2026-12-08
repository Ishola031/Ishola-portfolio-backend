
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenRefreshSerializer

from .serializers import (
    AdminLoginSerializer,
    AdminProfileSerializer,
    AdminPasswordChangeSerializer,
)

from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes,
)
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

def set_auth_cookies(response, access_token, refresh_token=None):
    secure = not settings.DEBUG

    response.set_cookie(
        key='access_token',
        value=access_token,
        httponly=True,
        secure=secure,
        samesite='Lax',
        path='/',
        max_age=15 * 60,
    )

    if refresh_token:
        response.set_cookie(
            key='refresh_token',
            value=refresh_token,
            httponly=True,
            secure=secure,
            samesite='Lax',
            path='/',
            max_age=7 * 24 * 60 * 60,
        )


def clear_auth_cookies(response):
    response.delete_cookie(
        'access_token',
        path='/',
        samesite='Lax'
    )

    response.delete_cookie(
        'refresh_token',
        path='/',
        samesite='Lax'
    )


# ==========================================
# ADMIN LOGIN
# ==========================================

class AdminLoginAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = AdminLoginSerializer(
            data=request.data,
            context={'request': request}
        )

        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']

        refresh = RefreshToken.for_user(user)
        access = refresh.access_token

        response = Response({
            'message': 'Login successful.',
            'user': AdminProfileSerializer(user).data,
        }, status=status.HTTP_200_OK)

        set_auth_cookies(
            response,
            str(access),
            str(refresh)
        )

        return response


# ==========================================
# ADMIN LOGOUT
# ==========================================
class AdminLogoutAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        refresh_token = request.COOKIES.get('refresh_token')

        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except TokenError:
                pass

        response = Response({
            'detail': 'Logged out successfully.'
        }, status=status.HTTP_200_OK)

        clear_auth_cookies(response)
        return response



# ==========================================
# REFRESH ACCESS TOKEN
# ==========================================
class AdminTokenRefreshAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        refresh_token = request.COOKIES.get('refresh_token')

        if not refresh_token:
            return Response(
                {'detail': 'Refresh token missing.'},
                status=401
            )

        try:
            serializer = TokenRefreshSerializer(
                data={'refresh': refresh_token}
            )
            serializer.is_valid(raise_exception=True)

            access_token = serializer.validated_data['access']
            new_refresh = serializer.validated_data.get(
                'refresh',
                refresh_token
            )

            response = Response({
                'detail': 'Token refreshed successfully.'
            })

            set_auth_cookies(
                response,
                access_token,
                new_refresh
            )

            return response

        except Exception:
            response = Response(
                {'detail': 'Session expired. Please log in again.'},
                status=401
            )
            clear_auth_cookies(response)
            return response


# ==========================================
# AUTHENTICATION STATUS
# ==========================================
class AdminAuthStatusAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'is_authenticated': True,
            'user': AdminProfileSerializer(request.user).data,
        })


# ==========================================
# ADMIN PROFILE
# ==========================================

class AdminProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = AdminProfileSerializer(request.user)
        return Response(serializer.data)

    def patch(self, request):
        serializer = AdminProfileSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'message': 'Profile updated successfully.',
            'user': serializer.data,
        })


# ==========================================
# CHANGE PASSWORD
# ==========================================
class AdminPasswordChangeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AdminPasswordChangeSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()

        response = Response({
            'message': 'Password changed successfully. Please log in again.'
        }, status=status.HTTP_200_OK)

        clear_auth_cookies(response)
        return response




@ensure_csrf_cookie
@api_view(['GET'])
@authentication_classes([])
@permission_classes([AllowAny])
def csrf_cookie(request):
    return Response({
        'detail': 'CSRF cookie set successfully.'
    })



class AdminLogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh_token = request.COOKIES.get('refresh_token')

        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except TokenError:
                pass

        response = Response({
            'detail': 'Logged out successfully.'
        })

        clear_auth_cookies(response)
        return response



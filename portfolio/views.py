
from rest_framework import generics
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view,permission_classes
from .pagination import ProjectPagination
from .models import (
    Technology,
    Project,
    Service,
    FAQ,
    SiteSettings,
)

from .serializers import (
    TechnologySerializer,
    ProjectSerializer,
    ServiceSerializer,
    FAQSerializer,
    SiteSettingsSerializer,
)


class PublicAPIView:
    permission_classes = [AllowAny]


class TechnologyListView(PublicAPIView, generics.ListAPIView):
    serializer_class = TechnologySerializer

    def get_queryset(self):
        return Technology.objects.filter(
            is_active=True
        ).order_by('name')


class ProjectListAPIView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [AllowAny]
    pagination_class = ProjectPagination

    def get_queryset(self):
        queryset = (
            Project.objects
            .filter(status='published')
            .prefetch_related('technologies', 'gallery')
        )

        category = self.request.query_params.get('category')
        featured = self.request.query_params.get('featured')

        if category:
            queryset = queryset.filter(category=category)

        if featured is not None:
            queryset = queryset.filter(
                featured=featured.lower() == 'true'
            )

        return queryset


class ProjectDetailView(PublicAPIView, generics.RetrieveAPIView):
    serializer_class = ProjectSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        return (
            Project.objects
            .filter(status='published')
            .prefetch_related('technologies', 'gallery')
        )


class ServiceListView(PublicAPIView, generics.ListAPIView):
    serializer_class = ServiceSerializer

    def get_queryset(self):
        return Service.objects.filter(
            is_active=True
        ).prefetch_related('technologies')


class FAQListView(PublicAPIView, generics.ListAPIView):
    serializer_class = FAQSerializer

    def get_queryset(self):
        return FAQ.objects.filter(is_active=True)


class SiteSettingsView(PublicAPIView, generics.RetrieveAPIView):
    serializer_class = SiteSettingsSerializer

    def get_object(self):
        settings, created = SiteSettings.objects.get_or_create(pk=1)
        return settings


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    return Response({
        'status': 'ok',
        'message': 'portfolio backend is running'
    })
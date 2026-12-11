
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import (
    MultiPartParser,
    FormParser,
    JSONParser,
)
from portfolio.models import (
    Project,
    ProjectImage,
    Technology,
    Service,
    FAQ,
    SiteSettings,
)

from contact.models import ContactMessage

from .permissions import IsAdminUser

from .serializers import (
    TechnologyAdminSerializer,
    ProjectAdminSerializer,
    ProjectImageAdminSerializer,
    ServiceAdminSerializer,
    FAQAdminSerializer,
    AdminContactMessageSerializer,
    AdminSiteSettingsSerializer,
)
from portfolio.serializers import AdminProjectSerializer


# ==========================================
# DASHBOARD OVERVIEW
# ==========================================

class AdminDashboardAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get(self, request):

        data = {
            'statistics': {
                'total_projects': Project.objects.count(),
                'published_projects': Project.objects.filter(
                    status='published'
                ).count(),
                'draft_projects': Project.objects.filter(
                    status='draft'
                ).count(),

                'total_technologies': Technology.objects.count(),
                'active_technologies': Technology.objects.filter(
                    is_active=True
                ).count(),

                'total_services': Service.objects.count(),
                'active_services': Service.objects.filter(
                    is_active=True
                ).count(),

                'total_faqs': FAQ.objects.count(),
                'active_faqs': FAQ.objects.filter(
                    is_active=True
                ).count(),

                'total_messages': ContactMessage.objects.count(),
                'new_messages': ContactMessage.objects.filter(
                    status='new'
                ).count(),
                'unread_messages': ContactMessage.objects.filter(
                    status='new'
                ).count(),
            },

            'recent_projects': ProjectAdminSerializer(
                Project.objects.order_by('-created_at')[:5],
                many=True,
                context={'request': request}
            ).data,

            'recent_messages': AdminContactMessageSerializer(
                ContactMessage.objects.order_by('-created_at')[:5],
                many=True,
                context={'request': request}
            ).data,
        }

        return Response(data)


# ==========================================
# BASE ADMIN VIEWSET
# ==========================================

class AdminBaseViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated, IsAdminUser]


# ==========================================
# PROJECT MANAGEMENT
# ==========================================

class AdminProjectViewSet(AdminBaseViewSet):

    serializer_class = AdminProjectSerializer

    queryset = Project.objects.prefetch_related(
        'technologies',
        'gallery'
    ).all()

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]


# ==========================================
# PROJECT GALLERY MANAGEMENT
# ==========================================

# class AdminProjectImageViewSet(AdminBaseViewSet):

#     serializer_class = ProjectImageAdminSerializer

#     queryset = ProjectImage.objects.select_related(
#         'project'
#     ).all()

from rest_framework.parsers import (
    MultiPartParser,
    FormParser,
    JSONParser,
)

class AdminProjectImageViewSet(AdminBaseViewSet):
    serializer_class = ProjectImageAdminSerializer
    queryset = ProjectImage.objects.select_related(
        'project'
    ).all()

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]


# ==========================================
# TECHNOLOGY MANAGEMENT
# ==========================================

class AdminTechnologyViewSet(AdminBaseViewSet):

    serializer_class = TechnologyAdminSerializer

    queryset = Technology.objects.all().order_by('name')


# ==========================================
# SERVICE MANAGEMENT
# ==========================================

class AdminServiceViewSet(AdminBaseViewSet):

    serializer_class = ServiceAdminSerializer

    queryset = Service.objects.prefetch_related(
        'technologies'
    ).all()


# ==========================================
# FAQ MANAGEMENT
# ==========================================

class AdminFAQViewSet(AdminBaseViewSet):

    serializer_class = FAQAdminSerializer

    queryset = FAQ.objects.all()


# ==========================================
# CONTACT MESSAGE MANAGEMENT
# ==========================================

class AdminContactMessageViewSet(AdminBaseViewSet):

    serializer_class = AdminContactMessageSerializer

    queryset = ContactMessage.objects.all().order_by(
        '-created_at'
    )

    http_method_names = [
        'get',
        'patch',
        'delete',
        'head',
        'options',
    ]


# ==========================================
# WEBSITE SETTINGS MANAGEMENT
# ==========================================

class AdminSiteSettingsAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_object(self):
        settings, created = SiteSettings.objects.get_or_create(pk=1)
        return settings

    def get(self, request):

        instance = self.get_object()

        serializer = AdminSiteSettingsSerializer(
            instance,
            context={'request': request}
        )

        return Response(serializer.data)

    def patch(self, request):

        instance = self.get_object()

        serializer = AdminSiteSettingsSerializer(
            instance,
            data=request.data,
            partial=True,
            context={'request': request}
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'message': 'Website settings updated successfully.',
            'settings': serializer.data,
        })

    def put(self, request):

        instance = self.get_object()

        serializer = AdminSiteSettingsSerializer(
            instance,
            data=request.data,
            context={'request': request}
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'message': 'Website settings updated successfully.',
            'settings': serializer.data,
        })

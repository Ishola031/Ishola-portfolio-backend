
from rest_framework import serializers

from portfolio.models import (
    Project,
    ProjectImage,
    Technology,
    Service,
    FAQ,
    SiteSettings,
)

from contact.models import ContactMessage


# ==========================================
# CLOUDINARY IMAGE FIELD
# ==========================================

class CloudinaryImageSerializerField(serializers.ImageField):

    def to_representation(self, value):
        if not value:
            return None

        return value.url


# ==========================================
# TECHNOLOGY SERIALIZER
# ==========================================

class TechnologyAdminSerializer(serializers.ModelSerializer):

    class Meta:
        model = Technology
        fields = [
            'id',
            'name',
            'icon',
            'is_active',
        ]

        read_only_fields = ['id']


# ==========================================
# PROJECT IMAGE SERIALIZER
# ==========================================

class ProjectImageAdminSerializer(serializers.ModelSerializer):

    image = CloudinaryImageSerializerField(
        required=False,
        allow_null=True,
    )

    class Meta:
        model = ProjectImage
        fields = [
            'id',
            'project',
            'image',
            'caption',
            'display_order',
        ]

        read_only_fields = ['id']


# ==========================================
# PROJECT SERIALIZER
# ==========================================

class ProjectAdminSerializer(serializers.ModelSerializer):

    cover_image = CloudinaryImageSerializerField(
        required=False,
        allow_null=True,
    )

    technologies = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Technology.objects.all(),
        required=False,
    )

    gallery = ProjectImageAdminSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'slug',
            'short_description',
            'description',
            'category',
            'cover_image',
            'technologies',
            'gallery',
            'live_url',
            'github_url',
            'featured',
            'status',
            'type',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]


# ==========================================
# SERVICE SERIALIZER
# ==========================================

class ServiceAdminSerializer(serializers.ModelSerializer):

    technologies = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Technology.objects.all(),
        required=False,
    )

    class Meta:
        model = Service
        fields = [
            'id',
            'title',
            'description',
            'icon',
            'technologies',
            'is_active',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
        ]


# ==========================================
# FAQ SERIALIZER
# ==========================================

class FAQAdminSerializer(serializers.ModelSerializer):

    class Meta:
        model = FAQ
        fields = [
            'id',
            'question',
            'answer',
            'is_active',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
        ]


# ==========================================
# WEBSITE SETTINGS SERIALIZER
# ==========================================

class AdminSiteSettingsSerializer(serializers.ModelSerializer):

    profile_image = CloudinaryImageSerializerField(
        required=False,
        allow_null=True,
    )

    class Meta:
        model = SiteSettings
        fields = [
            'id',
            'site_name',
            'site_description',
            'hero_heading',
            'hero_subheading',
            'about_heading',
            'about_description',
            'profile_image',
            'email',
            'phone',
            'location',
            'social_links',
            'seo_title',
            'seo_description',
            'seo_keywords',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'updated_at',
        ]


# ==========================================
# CONTACT MESSAGE SERIALIZER
# ==========================================

class AdminContactMessageSerializer(serializers.ModelSerializer):

    class Meta:
        model = ContactMessage
        fields = '__all__'

        read_only_fields = [
            'id',
            'created_at',
        ]


# ==========================================
# WEBSITE SETTINGS ALIAS
# ==========================================

class SiteSettingsAdminSerializer(AdminSiteSettingsSerializer):
    pass

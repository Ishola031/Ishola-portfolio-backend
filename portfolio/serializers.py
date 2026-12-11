from rest_framework import serializers
from .models import (
    Technology,
    Project,
    ProjectImage,
    Service,
    FAQ,
    SiteSettings,
)


class CloudinaryImageSerializerField(serializers.ImageField):
    def to_representation(self, value):
        if not value:
            return None

        return value.url


class TechnologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Technology
        fields = ['id', 'name', 'icon']


class ProjectImageSerializer(serializers.ModelSerializer):
    image = CloudinaryImageSerializerField(read_only=True)

    class Meta:
        model = ProjectImage
        fields = [
            'id',
            'image',
            'caption',
            'display_order',
        ]


class ProjectSerializer(serializers.ModelSerializer):
    cover_image = CloudinaryImageSerializerField(read_only=True)
    technologies = TechnologySerializer(many=True, read_only=True)
    gallery = ProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'slug',
            'short_description',
            'description',
            'category',
            'type',
            'cover_image',
            'technologies',
            'gallery',
            'live_url',
            'github_url',
            'featured',
            'created_at',
            'updated_at',
        ]


class ServiceSerializer(serializers.ModelSerializer):
    technologies = TechnologySerializer(many=True, read_only=True)

    class Meta:
        model = Service
        fields = [
            'id',
            'title',
            'description',
            'icon',
            'technologies',
        ]


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = [
            'id',
            'question',
            'answer',
        ]


class SiteSettingsSerializer(serializers.ModelSerializer):
    profile_image = CloudinaryImageSerializerField(read_only=True)

    class Meta:
        model = SiteSettings
        fields = [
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


class AdminProjectSerializer(serializers.ModelSerializer):
    cover_image = serializers.ImageField(
        required=False,
        allow_null=True
    )

    technologies = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Technology.objects.all(),
        required=False
    )

    gallery = ProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'slug',
            'short_description',
            'description',
            'category',
            'type',
            'cover_image',
            'technologies',
            'gallery',
            'live_url',
            'github_url',
            'featured',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'gallery',
            'created_at',
            'updated_at',
        ]

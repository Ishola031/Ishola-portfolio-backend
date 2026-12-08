
from django.contrib import admin
from .models import (
    Technology,
    Project,
    ProjectImage,
    Service,
    FAQ,
    SiteSettings,
)


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)
    list_editable = ('is_active',)


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'type',
        'status',
        'featured',
        'created_at',
    )
    list_filter = (
        'category',
        'type',
        'status',
        'featured',
    )
    search_fields = ('title', 'description', 'short_description')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('technologies',)
    inlines = [ProjectImageInline]
    list_editable = ('status', 'featured')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    list_display = ('project', 'caption', 'display_order')
    list_filter = ('project',)
    search_fields = ('project__title', 'caption')
    list_editable = ('display_order',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    filter_horizontal = ('technologies',)
    list_editable = ('is_active',)


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('question', 'answer')
    list_editable = ('is_active',)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('General Information', {
            'fields': ('site_name', 'site_description')
        }),
        ('Hero Section', {
            'fields': ('hero_heading', 'hero_subheading')
        }),
        ('About Section', {
            'fields': (
                'about_heading',
                'about_description',
                'profile_image',
            )
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'location')
        }),
        ('Social Media', {
            'fields': ('social_links',)
        }),
        ('SEO', {
            'fields': (
                'seo_title',
                'seo_description',
                'seo_keywords',
            )
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

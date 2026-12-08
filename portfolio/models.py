from django.db import models
from django.utils.text import slugify
from cloudinary.models import CloudinaryField

# PROJECTS
class Technology(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=150, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web-development', 'Web Development'),
        ('graphic-design', 'Graphic Design'),
    ]

    TYPE_CHOICES = [
        ('client-project', 'Client Project'),
        ('personal-project', 'Personal Project'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    short_description = models.CharField(max_length=300)
    description = models.TextField(blank=True, null=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    cover_image = CloudinaryField(
        'image',
        folder='portfolio/projects/covers',
        blank=True,
        null=True
    )
    technologies = models.ManyToManyField(Technology, related_name='project_technologies')
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='draft')
    type = models.CharField(max_length=20,choices=TYPE_CHOICES,default='personal-project')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1

            while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class ProjectImage(models.Model):
    project = models.ForeignKey(Project,on_delete=models.CASCADE,related_name='gallery')
    image = CloudinaryField('image', folder='projects/gallery/', blank=True, null=True)
    caption = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return f'{self.project.title} - Image'

class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(max_length=150, blank=True)
    technologies = models.ManyToManyField(Technology, related_name='service_technologies')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

class FAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return self.question


# ==========================================
# WEBSITE SETTINGS
# ==========================================
class SiteSettings(models.Model):
    # General information
    site_name = models.CharField(max_length=150, default='Ishola')
    site_description = models.TextField(blank=True)

    # Hero section
    hero_heading = models.CharField(max_length=255, blank=True)
    hero_subheading = models.TextField(blank=True)

    # About section
    about_heading = models.CharField(max_length=255, blank=True)
    about_description = models.TextField(blank=True)
    profile_image = CloudinaryField('image', folder='site/profile/', blank=True, null=True)

    # Contact information
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=150, blank=True)

    # Social media links
    social_links = models.JSONField(default=list, blank=True)

    # SEO
    seo_title = models.CharField(max_length=255, blank=True)
    seo_description = models.TextField(blank=True)
    seo_keywords = models.CharField(max_length=500, blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    def __str__(self):
        return 'Portfolio Settings'



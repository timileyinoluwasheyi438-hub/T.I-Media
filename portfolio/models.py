from django.db import models
from django.utils.text import slugify
from cloudinary.models import CloudinaryField

class Project(models.Model):
    """Video projects for Work page."""
    CATEGORY_CHOICES = [
        ('music_video', 'Music Video'),
        ('documentary', 'Documentary'),
        ('brand_film', 'Brand Film'),
        ('commercial', 'Commercial'),
        ('short_film', 'Short Film'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    year = models.PositiveIntegerField()
    description = models.TextField()
    short_desc = models.CharField(max_length=300, blank=True)

    # Direct upload (Cloudinary widget) — keep for when upload works fine
    video = CloudinaryField('video', folder='portfolio/videos/', blank=True, null=True, resource_type='video')
    thumbnail = CloudinaryField('image', folder='portfolio/thumbnails/', blank=True, null=True)

    # Paste-a-link option — use this instead when uploading direct is unreliable
    video_url = models.URLField(blank=True, null=True, help_text="Paste Cloudinary/YouTube video link here instead of uploading")
    thumbnail_url = models.URLField(blank=True, null=True, help_text="Paste Cloudinary image link here instead of uploading")

    client = models.CharField(max_length=200, blank=True)
    duration = models.CharField(max_length=50, blank=True, help_text="e.g. 3:45")
    is_featured = models.BooleanField(default=False, help_text="Show on homepage")
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-year', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} ({self.year})"

    @property
    def get_video(self):
        """Returns video_url if set, otherwise the uploaded video."""
        return self.video_url or (self.video.url if self.video else None)

    @property
    def get_thumbnail(self):
        """Returns thumbnail_url if set, otherwise the uploaded thumbnail."""
        return self.thumbnail_url or (self.thumbnail.url if self.thumbnail else None)



class Testimonial(models.Model):
    """Client testimonials."""
    quote = models.TextField()
    author_name = models.CharField(max_length=200)
    author_role = models.CharField(max_length=200)
    author_image = models.ImageField(upload_to='testimonials/', blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.author_name} - {self.author_role}"


class Tool(models.Model):
    """Editing tools with images for Toolkit section."""
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='tools/', help_text="Tool logo/icon image")
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class PricingPackage(models.Model):
    """Pricing packages for Pricing page."""
    title = models.CharField(max_length=200, help_text="e.g. Basic Edit")
    duration = models.CharField(max_length=100, help_text="e.g. Up to 3 minutes")
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price in USD")
    description = models.TextField(blank=True, help_text="What's included")
    is_featured = models.BooleanField(default=False, help_text="Highlight this package")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.title} - ${self.price}"


class AboutInfo(models.Model):
    """About page content."""
    bio = models.TextField()
    hero_image = models.ImageField(upload_to='about/', blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "About Info"

    def __str__(self):
        return "About Page Content"


class SiteSettings(models.Model):
    
    site_title = models.CharField(max_length=200, default="TI Media")
    tagline = models.CharField(max_length=300, default="Videography & Video Editing")
    email = models.EmailField(default="hello@timedia.com")
    location = models.CharField(max_length=200, default="Available Worldwide")
    whatsapp_number = models.CharField(max_length=50, blank=True, help_text="Full number with country code, e.g. 2348012345678")
    whatsapp_message = models.TextField(blank=True, default="Hi, I'm interested in your video editing services.")
    instagram_url = models.URLField(blank=True)
    tiktok_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    hero_quote = models.TextField(blank=True)
    hero_subtitle = models.TextField(blank=True)
    cta_text = models.CharField(max_length=300, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Site Settings"
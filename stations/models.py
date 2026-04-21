from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.templatetags.static import static


def validate_pincode(value):
    """Validate Indian pin code (6 digits)"""
    if not value.isdigit() or len(value) != 6:
        raise ValidationError('Pin code must be exactly 6 digits')


class Station(models.Model):
    STATUS_CHOICES = [
        ('operational', 'Operational'),
        ('maintenance', 'Maintenance'),
        ('inactive', 'Inactive'),
    ]
    
    CONNECTOR_CHOICES = [
        ('ccs', 'CCS'),
        ('type2', 'Type 2'),
        ('chademo', 'CHAdeMO'),
        ('ac', 'AC Charger'),
    ]

    name = models.CharField(
        max_length=100,
        validators=[RegexValidator(
            regex=r'^[a-zA-Z0-9\s\-.,]+$',
            message='Station name can only contain letters, numbers, spaces, hyphens, dots and commas'
        )]
    )
    location_address = models.TextField()
    pin_code = models.CharField(
        max_length=6,
        validators=[validate_pincode]
    )
    connector_type = models.CharField(
        max_length=20,
        choices=CONNECTOR_CHOICES
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='operational'
    )
    image = models.ImageField(upload_to='station_images/', blank=True, null=True)
    absolute_link = models.URLField(max_length=500,blank=True, null=True, help_text="Absolute URL (e.g., https://example.com)")
    relative_link = models.CharField(max_length=500, blank=True, null=True, help_text="Relative path (e.g., /stations/station-1)")
    google_maps_url = models.CharField(max_length=500, blank=True, null=True, help_text="Google Maps URL for the station location")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Stations'

    def __str__(self):
        return f"{self.name} - {self.get_status_display()}"
    
    @property
    def image_url(self):
        """Get absolute URL for image - prioritize: uploaded image > absolute_link > relative_link > placeholder"""
        if self.image:
            return self.image.url
        elif self.absolute_link:
            return self.absolute_link
        elif self.relative_link:
            return self.relative_link
        return static('images/placeholder.jpg')
    
    @property
    def image_path(self):
        """Get relative path for image"""
        if self.image:
            return f"media/{self.image.name}"
        return "media/placeholder.jpg"

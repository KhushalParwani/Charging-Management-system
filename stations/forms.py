from django import forms
from django.core.exceptions import ValidationError
from .models import Station


def validate_pincode_form(value):
    """Validate pin code in form"""
    if not value.isdigit() or len(value) != 6:
        raise ValidationError('Pin code must be exactly 6 digits')


class StationForm(forms.ModelForm):
    pin_code = forms.CharField(
        max_length=6,
        validators=[validate_pincode_form],
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': '6-digit pin code',
            'pattern': '[0-9]{6}',
            'title': 'Pin code must be exactly 6 digits'
        })
    )
    
    class Meta:
        model = Station
        fields = ['name', 'location_address', 'pin_code', 'connector_type', 'status', 'image', 'absolute_link', 'relative_link', 'google_maps_url']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter station name',
                'required': 'required'
            }),
            'location_address': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Enter complete address (e.g., 123 Main St, New York, NY 10001)',
                'rows': 3,
                'required': 'required'
            }),
            'connector_type': forms.Select(attrs={
                'class': 'form-select',
                'required': 'required'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
                'required': 'required'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-input',
                'accept': 'image/*',
                'required': False
            }),
            'absolute_link': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://example.com/station-1',
                'required': False
            }),
            'relative_link': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '/stations/station-1 or /detail/123',
                'required': False
            }),
            'google_maps_url': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://maps.google.com/?q=latitude,longitude or https://goo.gl/maps/...',
                'required': False
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name:
            raise ValidationError('Station name is required')
        if len(name) < 3:
            raise ValidationError('Station name must be at least 3 characters')
        return name

    def clean_pin_code(self):
        pin_code = self.cleaned_data.get('pin_code')
        if not pin_code:
            raise ValidationError('Pin code is required')
        if not pin_code.isdigit():
            raise ValidationError('Pin code must contain only digits')
        if len(pin_code) != 6:
            raise ValidationError('Pin code must be exactly 6 digits')
        return pin_code

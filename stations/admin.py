from django.contrib import admin
from django.utils.html import format_html
from .models import Station


@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
    list_display = ('name', 'location_display', 'connector_type_display', 'status_display', 'pin_code', 'image_preview', 'created_at')
    list_filter = ('status', 'connector_type', 'created_at')
    search_fields = ('name', 'location_address', 'pin_code')
    readonly_fields = ('created_at', 'updated_at', 'image_preview_large')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Station Information', {
            'fields': ('name', 'location_address', 'pin_code')
        }),
        ('Configuration', {
            'fields': ('connector_type', 'status')
        }),
        ('Media', {
            'fields': ('image', 'image_preview_large')
        }),
        ('Links', {
            'fields': ('absolute_link', 'relative_link', 'google_maps_url'),
            'description': 'Optional links for station resources'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['make_operational', 'make_maintenance', 'make_inactive']
    
    def status_display(self, obj):
        """Display status with color coding"""
        colors = {
            'operational': '#34a853',
            'maintenance': '#fbbc04',
            'inactive': '#ea4335',
        }
        color = colors.get(obj.status, '#5f6368')
        return format_html(
            '<span style="color: white; background-color: {}; padding: 5px 10px; border-radius: 5px; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_display.short_description = 'Status'
    
    def connector_type_display(self, obj):
        """Display connector type with icon"""
        icons = {
            'ccs': '⚡',
            'type2': '🔌',
            'chademo': '🔋',
            'ac': '~',
        }
        icon = icons.get(obj.connector_type, '🔌')
        return format_html(
            '{} {}',
            icon,
            obj.get_connector_type_display()
        )
    connector_type_display.short_description = 'Connector Type'
    
    def location_display(self, obj):
        """Display location truncated"""
        location = obj.location_address
        if len(location) > 50:
            return location[:50] + '...'
        return location
    location_display.short_description = 'Location'
    
    def image_preview(self, obj):
        """Show small image preview in list"""
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius: 5px; object-fit: cover;" />',
                obj.image.url
            )
        return '—'
    image_preview.short_description = 'Image'
    
    def image_preview_large(self, obj):
        """Show large image preview in edit form"""
        if obj.image:
            return format_html(
                '<img src="{}" width="200" height="200" style="border-radius: 8px; object-fit: cover;" />',
                obj.image.url
            )
        return 'No image uploaded'
    image_preview_large.short_description = 'Current Image'
    
    def make_operational(self, request, queryset):
        """Bulk action to mark stations as operational"""
        updated = queryset.update(status='operational')
        self.message_user(request, f'{updated} station(s) marked as operational.')
    make_operational.short_description = '✓ Mark selected as Operational'
    
    def make_maintenance(self, request, queryset):
        """Bulk action to mark stations as maintenance"""
        updated = queryset.update(status='maintenance')
        self.message_user(request, f'{updated} station(s) marked as Maintenance.')
    make_maintenance.short_description = '🔧 Mark selected as Maintenance'
    
    def make_inactive(self, request, queryset):
        """Bulk action to mark stations as inactive"""
        updated = queryset.update(status='inactive')
        self.message_user(request, f'{updated} station(s) marked as Inactive.')
    make_inactive.short_description = '✗ Mark selected as Inactive'
    
    def get_readonly_fields(self, request, obj=None):
        """Make certain fields read-only when editing"""
        if obj:  # Editing an existing object
            return self.readonly_fields + ('created_at',)
        return self.readonly_fields


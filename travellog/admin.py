from django.contrib import admin
from .models import Destination, DestinationPhoto, Postcard

# Attributes that can be edited in admin view for the DestinationPhoto model
class DestinationPhotoInline(admin.TabularInline):
    model = DestinationPhoto
    extra = 1


# Attributes that can be edited in admin view for the Destination model
@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('country_name', 'city_or_region', 'map_x', 'map_y', 'related_project')
    inlines = [DestinationPhotoInline]


# Attributes that can be edited in admin view for the Postcard model
@admin.register(Postcard)
class PostcardAdmin(admin.ModelAdmin):
    list_display = ('sender_name', 'destination', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'destination')
    list_editable = ('is_approved',)

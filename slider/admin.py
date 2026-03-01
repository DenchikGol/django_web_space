from adminsortable2.admin import SortableAdminMixin
from django.contrib import admin
from django.utils.html import format_html
from easy_thumbnails.files import get_thumbnailer

from .models import Slide


@admin.register(Slide)
class SlideAdmin(SortableAdminMixin, admin.ModelAdmin):  # type: ignore[misc]
    list_display = ["thumbnail", "title", "order"]
    list_per_page = 20

    @admin.display(description="Миниатюра")
    def thumbnail(self, obj):
        if obj.image:
            thumbnailer = get_thumbnailer(obj.image)
            thumb = thumbnailer.get_thumbnail({"size": (80, 80), "crop": True})

            if thumb:
                return format_html(
                    '<img src="{}" width="80" height="80" style="object-fit: cover;" />',
                    thumb.url,
                )
        return "Нет изображения"

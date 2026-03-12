from django.contrib import admin
from .models import VideoSlide, Projects, MediaLibrary

admin.site.register(VideoSlide)
admin.site.register(MediaLibrary) # Useful to have to select images

@admin.register(Projects)
class ProjectsAdmin(admin.ModelAdmin):

    list_display = ('project_title', 'project_status', 'is_featured_product')
    filter_horizontal = ('gallery_images',)
    prepopulated_fields = {"slug": ("project_title",)}

from .models import Services, Menus, MenuItems, Pages

@admin.register(Services)
class ServicesAdmin(admin.ModelAdmin):
    list_display = ('title',)
    prepopulated_fields = {"slug": ("title",)}

admin.site.register(Menus)
admin.site.register(MenuItems)
admin.site.register(Pages)


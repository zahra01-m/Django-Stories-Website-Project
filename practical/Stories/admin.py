from django.contrib import admin
from .models import story

class StoryAdmin(admin.ModelAdmin):
    list_display=("title","date_upload","author",)
    list_filter=("title","author","date_upload",)
    prepopulated_fields={"slug":("title",)}
# Register your models here.
admin.site.register(story,StoryAdmin)
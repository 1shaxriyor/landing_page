from django.contrib import admin

import main.models as models

@admin.register(models.Contact)
class ContactAdmin(admin.ModelAdmin):
    list_filter = ("added_at",)
    search_fields = ("name", "email")
    list_display_links = ("id", "name")
    list_display = ("id", "name", "email", "subject", "added_at")
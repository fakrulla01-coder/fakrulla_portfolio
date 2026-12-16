from django.contrib import admin
from .models import PortfolioContent, Service, Project

@admin.register(PortfolioContent)
class PortfolioContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Brand & Hero", {"fields": ("site_name", "architect_name", "role_title", "hero_headline", "hero_intro", "tagline")}),
        ("About & Highlights", {"fields": ("about_title", "about_text", "experience_years", "projects_count")}),
        ("Contact & Footer", {"fields": ("email", "phone", "location", "footer_text")}),
    )
    def has_add_permission(self, request):
        return not PortfolioContent.objects.exists()

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order")
    list_editable = ("order",)
    search_fields = ("title",)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "location", "year", "featured", "order")
    list_filter = ("category", "featured")
    list_editable = ("featured", "order")
    search_fields = ("title", "description", "location")

from django.db import models

class PortfolioContent(models.Model):
    site_name = models.CharField(max_length=120, default="Studio Atelier")
    architect_name = models.CharField(max_length=120, default="Alex Morgan")
    role_title = models.CharField(max_length=180, default="Principal Architect & Design Director")
    hero_headline = models.CharField(max_length=240, default="Spaces shaped by purpose.\nArchitecture built to last.")
    hero_intro = models.TextField(default="Thoughtful architecture, refined detail, and enduring design. Two decades of turning ideas into meaningful places.")
    about_title = models.CharField(max_length=180, default="Design with clarity. Build with confidence.")
    about_text = models.TextField(default="With 20 years of experience across residential, commercial, and hospitality projects, I bring a considered approach to every brief—from the first sketch to the final detail. My practice balances creativity, technical precision, and a deep respect for the people who use each space.")
    experience_years = models.CharField(max_length=30, default="20+")
    projects_count = models.CharField(max_length=30, default="80+")
    tagline = models.CharField(max_length=180, default="Thoughtful spaces. Lasting impact.")
    email = models.EmailField(default="hello@studioatelier.com")
    phone = models.CharField(max_length=60, default="+91 98765 43210")
    location = models.CharField(max_length=120, default="Hyderabad, India")
    footer_text = models.CharField(max_length=240, default="Architecture shaped around people, place, and possibility.")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Portfolio Content"

    class Meta:
        verbose_name = "Portfolio Content"
        verbose_name_plural = "Portfolio Content"

class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["order", "title"]
    def __str__(self):
        return self.title

class Project(models.Model):
    title = models.CharField(max_length=160)
    category = models.CharField(max_length=100, default="Residential")
    location = models.CharField(max_length=120, blank=True)
    year = models.CharField(max_length=20, blank=True)
    description = models.TextField()
    image_url = models.URLField(blank=True, help_text="Optional image URL. Use a hosted project image.")
    featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["order", "-year", "title"]
    def __str__(self):
        return self.title

from django.contrib import admin
from .models import Hero, Artifact


@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('name', 'rarity', 'attribute', 'role', 'speed', 'atk', 'hp', 'cp')
    list_filter = ('rarity', 'attribute', 'role', 'zodiac')
    search_fields = ('name', 'slug', 'code')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Artifact)
class ArtifactAdmin(admin.ModelAdmin):
    list_display = ('name', 'rarity', 'role', 'attack', 'health', 'defense')
    list_filter = ('rarity', 'role')
    search_fields = ('name', 'code')
    readonly_fields = ('created_at', 'updated_at')

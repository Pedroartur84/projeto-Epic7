from django.db import models


class Hero(models.Model):
    slug = models.SlugField(max_length=120, unique=True, db_index=True)
    name = models.CharField(max_length=120)
    code = models.CharField(max_length=20, blank=True, db_index=True)
    rarity = models.PositiveSmallIntegerField(default=3)
    attribute = models.CharField(max_length=20, blank=True)  # fire, ice, earth, light, dark
    role = models.CharField(max_length=30, blank=True)       # warrior, knight, thief, ranger, mage, soul-weaver, assassin
    zodiac = models.CharField(max_length=30, blank=True)

    # Assets
    icon_url = models.URLField(blank=True)
    thumbnail_url = models.URLField(blank=True)
    image_url = models.URLField(blank=True)

    # Stats calculados (lv60 6★ fully awakened) - campos principais para filtros
    atk = models.PositiveIntegerField(null=True, blank=True)
    hp = models.PositiveIntegerField(null=True, blank=True)
    defense = models.PositiveIntegerField(null=True, blank=True)
    speed = models.PositiveIntegerField(null=True, blank=True)
    crit_chance = models.FloatField(null=True, blank=True)
    crit_damage = models.FloatField(null=True, blank=True)
    effectiveness = models.FloatField(null=True, blank=True)
    effect_resistance = models.FloatField(null=True, blank=True)
    cp = models.PositiveIntegerField(null=True, blank=True)

    # Dados brutos completos (skills, self_devotion, calculatedStatus completo, etc.)
    raw_data = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-rarity', 'name']
        verbose_name = 'Herói'
        verbose_name_plural = 'Heróis'

    def __str__(self):
        return f"{self.name} ({self.rarity}★)"


class Artifact(models.Model):
    code = models.CharField(max_length=20, unique=True, db_index=True)
    name = models.CharField(max_length=120)
    rarity = models.PositiveSmallIntegerField(default=3)
    role = models.CharField(max_length=30, blank=True)  # ou "all"

    # Stats base (geralmente atk e health)
    attack = models.PositiveIntegerField(default=0)
    health = models.PositiveIntegerField(default=0)
    defense = models.PositiveIntegerField(default=0)

    raw_data = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-rarity', 'name']
        verbose_name = 'Artefato'
        verbose_name_plural = 'Artefatos'

    def __str__(self):
        return f"{self.name} ({self.rarity}★)"

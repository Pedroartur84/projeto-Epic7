"""
Importa heróis e artefatos a partir dos JSONs públicos do Fribbels Optimizer.
Uso:
    python manage.py import_e7_data
    python manage.py import_e7_data --heroes-only
    python manage.py import_e7_data --artifacts-only
"""
from django.core.management.base import BaseCommand
from django.conf import settings
import requests
from core.models import Hero, Artifact


class Command(BaseCommand):
    help = 'Importa dados de heróis e artefatos do Epic Seven (fonte Fribbels)'

    def add_arguments(self, parser):
        parser.add_argument('--heroes-only', action='store_true')
        parser.add_argument('--artifacts-only', action='store_true')
        parser.add_argument('--clear', action='store_true', help='Apaga todos os registros antes de importar')

    def handle(self, *args, **options):
        if options['clear']:
            if not options['artifacts_only']:
                deleted, _ = Hero.objects.all().delete()
                self.stdout.write(self.style.WARNING(f'Removidos {deleted} heróis'))
            if not options['heroes_only']:
                deleted, _ = Artifact.objects.all().delete()
                self.stdout.write(self.style.WARNING(f'Removidos {deleted} artefatos'))

        if not options['artifacts_only']:
            self.import_heroes()
        if not options['heroes_only']:
            self.import_artifacts()

        self.stdout.write(self.style.SUCCESS('Importação finalizada.'))

    def import_heroes(self):
        url = settings.E7_HERO_DATA_URL
        self.stdout.write(f'Baixando heróis de {url} ...')
        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        data = resp.json()

        created = updated = 0
        for name, hero_data in data.items():
            slug = hero_data.get('_id') or name.lower().replace(' ', '-')
            stats = (
                hero_data.get('calculatedStatus', {})
                .get('lv60SixStarFullyAwakened')
                or hero_data.get('calculatedStatus', {}).get('lv50FiveStarFullyAwakened')
                or {}
            )
            assets = hero_data.get('assets', {})

            defaults = {
                'name': hero_data.get('name', name),
                'code': hero_data.get('code', ''),
                'rarity': hero_data.get('rarity', 3),
                'attribute': hero_data.get('attribute', ''),
                'role': hero_data.get('role', ''),
                'zodiac': hero_data.get('zodiac', ''),
                'icon_url': assets.get('icon', ''),
                'thumbnail_url': assets.get('thumbnail', ''),
                'image_url': assets.get('image', ''),
                'atk': stats.get('atk'),
                'hp': stats.get('hp'),
                'defense': stats.get('def'),
                'speed': stats.get('spd'),
                'crit_chance': stats.get('chc'),
                'crit_damage': stats.get('chd'),
                'effectiveness': stats.get('eff'),
                'effect_resistance': stats.get('efr'),
                'cp': stats.get('cp'),
                'raw_data': hero_data,
            }

            obj, was_created = Hero.objects.update_or_create(
                slug=slug,
                defaults=defaults,
            )
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(self.style.SUCCESS(
            f'Heróis: {created} criados, {updated} atualizados (total fonte: {len(data)})'
        ))

    def import_artifacts(self):
        url = settings.E7_ARTIFACT_DATA_URL
        self.stdout.write(f'Baixando artefatos de {url} ...')
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        data = resp.json()

        created = updated = 0
        for name, art_data in data.items():
            code = art_data.get('code') or name.lower().replace(' ', '-')
            stats = art_data.get('stats', {})

            defaults = {
                'name': art_data.get('name', name),
                'rarity': art_data.get('rarity', 3),
                'role': art_data.get('role', ''),
                'attack': stats.get('attack', 0) or 0,
                'health': stats.get('health', 0) or 0,
                'defense': stats.get('defense', 0) or 0,
                'raw_data': art_data,
            }

            obj, was_created = Artifact.objects.update_or_create(
                code=code,
                defaults=defaults,
            )
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(self.style.SUCCESS(
            f'Artefatos: {created} criados, {updated} atualizados (total fonte: {len(data)})'
        ))

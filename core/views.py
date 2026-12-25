from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Hero, Artifact


def home(request):
    return render(request, 'core/home.html', {
        'hero_count': Hero.objects.count(),
        'artifact_count': Artifact.objects.count(),
    })


def hero_list(request):
    qs = Hero.objects.all()
    q = request.GET.get('q', '').strip()
    rarity = request.GET.get('rarity')
    attribute = request.GET.get('attribute')
    role = request.GET.get('role')

    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(slug__icontains=q))
    if rarity:
        qs = qs.filter(rarity=rarity)
    if attribute:
        qs = qs.filter(attribute=attribute)
    if role:
        qs = qs.filter(role=role)

    return render(request, 'core/hero_list.html', {
        'heroes': qs,
        'q': q,
        'rarity': rarity or '',
        'attribute': attribute or '',
        'role': role or '',
        'attributes': Hero.objects.order_by('attribute').values_list('attribute', flat=True).distinct(),
        'roles': Hero.objects.order_by('role').values_list('role', flat=True).distinct(),
    })


def hero_detail(request, slug):
    hero = get_object_or_404(Hero, slug=slug)
    return render(request, 'core/hero_detail.html', {'hero': hero})


def artifact_list(request):
    qs = Artifact.objects.all()
    q = request.GET.get('q', '').strip()
    rarity = request.GET.get('rarity')
    role = request.GET.get('role')

    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(code__icontains=q))
    if rarity:
        qs = qs.filter(rarity=rarity)
    if role:
        qs = qs.filter(role=role)

    return render(request, 'core/artifact_list.html', {
        'artifacts': qs,
        'q': q,
        'rarity': rarity or '',
        'role': role or '',
        'roles': Artifact.objects.order_by('role').values_list('role', flat=True).distinct(),
    })

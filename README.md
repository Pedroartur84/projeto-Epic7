# projeto-Epic7 — Site de dados do Epic Seven

Site completo de dados do Epic Seven (heróis, artefatos, filtros e busca) feito com **Django + SQLite + Bootstrap**.

## Stack
- Django 5/6
- SQLite (fácil trocar depois para Postgres)
- Bootstrap 5 (CDN)
- Fonte de dados: JSON públicos do Fribbels Optimizer

## Como rodar

```bash
# Dependências (recomenda-se venv)
pip install -r requirements.txt

# Migrações
python manage.py migrate

# Importar dados (heróis + artefatos)
python manage.py import_e7_data

# Criar superusuário (opcional)
python manage.py createsuperuser

# Servidor
python manage.py runserver
```

Acesse: http://127.0.0.1:8000/

## Comandos úteis

```bash
python manage.py import_e7_data              # importa / atualiza tudo
python manage.py import_e7_data --clear      # apaga e reimporta
python manage.py import_e7_data --heroes-only
python manage.py import_e7_data --artifacts-only
```

## Estrutura

- `core/` — models (Hero, Artifact), views, admin, management command
- `templates/` — base + listas + detalhe com Bootstrap dark theme
- Dados brutos ficam no campo `raw_data` (JSON) para extensão futura (skills, builds, tier lists etc.)

## Próximos passos sugeridos
1. Página de detalhe de artefato
2. Builds / tier lists (model + seed manual ou outra fonte)
3. Busca avançada e comparação de heróis
4. Deploy (Railway, Render, Fly.io, etc.)

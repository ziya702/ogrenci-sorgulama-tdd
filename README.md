# Öğrenci Sorgulama

## Kurulum (Windows)
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

macOS/Linux için etkinleştirme: `source .venv/bin/activate`

## Çalıştırma
    python manage.py runserver 127.0.0.1:8000

## Testler (sunucu ikinci terminalde açıkken; Chrome gerekir)
    python -m pytest -v

import os
import sys
import django

def setup():
    app_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'app'))
    sys.path.append(app_path)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
    django.setup()



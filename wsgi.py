import os

from django.core.wsgi import get_wsgi_application

# Replace 'myproject' with your actual project folder name
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'devices.settings')

application = get_wsgi_application()
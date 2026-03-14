"""
ASGI entrypoint for Vercel deployment.
"""

import os
import sys

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ellart.settings')

from django.core.asgi import get_asgi_application

application = get_asgi_application()
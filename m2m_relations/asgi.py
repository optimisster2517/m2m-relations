"""
ASGI config for m2m_relations project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'm2m_relations.settings')

application = get_asgi_application()

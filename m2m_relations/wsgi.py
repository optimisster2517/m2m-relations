"""
WSGI config for m2m_relations project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'm2m_relations.settings')

application = get_wsgi_application()

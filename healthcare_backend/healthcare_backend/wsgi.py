"""
WSGI config for healthcare_backend project.

Auto-runs database migrations on startup so tables are always up to date.
"""

import os
import sys
from pathlib import Path

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthcare_backend.settings')

# Load .env from project root (two levels up from this file)
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent.parent.parent / '.env')

application = get_wsgi_application()


def run_migrations():
    """Auto-apply any pending migrations when the WSGI server starts."""
    try:
        from django.core.management import call_command
        call_command('migrate', '--run-syncdb', verbosity=1, interactive=False)
    except Exception as e:
        print(f"⚠️  Auto-migration warning: {e}", file=sys.stderr)


run_migrations()

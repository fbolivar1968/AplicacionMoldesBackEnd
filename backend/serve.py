import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")

from django.core.wsgi import get_wsgi_application
from waitress import serve

application = get_wsgi_application()

if __name__ == "__main__":
    HOST = os.environ.get("DJANGO_HOST", "0.0.0.0")
    PORT = int(os.environ.get("DJANGO_PORT", "8000"))
    print(f"Sirviendo Django en http://{HOST}:{PORT} .....", flush=True)
    serve(
        application,
        host=HOST,
        port=PORT,
        threads=8,
        connection_limit=200,
        channel_timeout=120,
        url_scheme="http",
    )
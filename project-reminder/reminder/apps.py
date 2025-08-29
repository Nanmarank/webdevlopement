from django.apps import AppConfig
import threading
import sys
import os

class ReminderConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'reminder'

    def ready(self):
        # Don’t run scheduler during migrations
        if 'migrate' in sys.argv or 'makemigrations' in sys.argv:
            return

        # ✅ Only start once (ignore autoreloader child process)
        if os.environ.get('RUN_MAIN') != 'true':
            return

        from . import scheduler

        def run_scheduler():
            scheduler.start()

        threading.Thread(target=run_scheduler, daemon=True).start()

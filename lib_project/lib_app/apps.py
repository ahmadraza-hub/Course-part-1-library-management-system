from django.apps import AppConfig
from django.conf import settings


class LibAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'lib_app'

    def ready(self):
        from django.contrib.auth.models import User
        try:
            if not User.objects.filter(username="admin").exists():
                User.objects.create_superuser(
                    username="admin",
                    email="admin@example.com",
                    password="admin123"
                )
                print("✅ Default admin created: username=admin, password=admin123")
        except Exception as e:
            print("Admin auto-create skipped:", e)

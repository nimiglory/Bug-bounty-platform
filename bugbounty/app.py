from django.apps import AppConfig

class BugbountyConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "bugbounty"

    def ready(self):
        import bugbounty.celery

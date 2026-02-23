# waste/apps.py
from django.apps import AppConfig

class WasteConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'waste'
    verbose_name = 'Street Waste Management'
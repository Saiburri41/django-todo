from django.contrib import admin
from .models import Task   # import your model

# Simple registration
admin.site.register(Task)

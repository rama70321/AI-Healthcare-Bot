from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import ChatHistory

admin.site.register(ChatHistory)
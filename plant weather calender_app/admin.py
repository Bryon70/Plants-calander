from django.contrib import admin
from .models import Poultry  # Import your Poultry model

# Register your models here.
@admin.register(Poultry)
class PoultryAdmin(admin.ModelAdmin):
    list_display = ('breed', 'white_eggs', 'brown_eggs', 'cracked_eggs', 'feed', 'quantity')

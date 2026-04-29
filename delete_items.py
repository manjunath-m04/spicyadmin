#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'spicybackend.settings')
django.setup()

from spicyadmin.models import MenuItem

# Delete all menu items
count = MenuItem.objects.count()
MenuItem.objects.all().delete()

print(f'✓ Successfully deleted {count} items from the website!')
print(f'  Remaining items: {MenuItem.objects.count()}')

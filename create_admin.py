#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'spicybackend.settings')
django.setup()

from django.contrib.auth.models import User

# Create superuser
username = 'manjunath'
email = 'manjunath@example.com'
password = 'qasdf'

# Check if user already exists
if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
    print(f'✓ Superuser created successfully!')
    print(f'  Username: {username}')
    print(f'  Email: {email}')
    print(f'  Password: {password}')
else:
    print(f'✓ Superuser already exists with username: {username}')

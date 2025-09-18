from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import os

# This is the command for the cron
# python manage.py seed_admin --username=myadmin --email=myadmin@example.com --password=Secret123


User = get_user_model()

class Command(BaseCommand):
    help = 'Create an admin user dynamically'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, help='Admin username')
        parser.add_argument('--email', type=str, help='Admin email')
        parser.add_argument('--password', type=str, help='Admin password')

    def handle(self, *args, **options):
        username = options.get('username') or os.environ.get('ADMIN_USER', 'admin')
        email = options.get('email') or os.environ.get('ADMIN_EMAIL', 'admin@example.com')
        password = options.get('password') or os.environ.get('ADMIN_PASS', 'admin123')

        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f"Admin '{username}' already exists"))
        else:
            User.objects.create_superuser(username=username, email=email, password=password, role='admin')
            self.stdout.write(self.style.SUCCESS(f"Admin '{username}' created successfully"))

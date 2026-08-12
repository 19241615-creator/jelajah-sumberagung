from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Creates default admin superuser if not existing'

    def handle(self, *args, **options):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@sumberagung.id', 'admin123')
            self.stdout.write(self.style.SUCCESS('Superuser "admin" created successfully with password "admin123"'))
        else:
            self.stdout.write('Superuser "admin" already exists.')

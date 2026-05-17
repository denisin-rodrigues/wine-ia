from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Creates a platform_admin user'

    def handle(self, *args, **options):
        email = 'admin@wineia.com'
        if not User.objects.filter(email=email).exists():
            user = User.objects.create_superuser(
                email=email,
                password='adminpassword123',
                first_name='Platform',
                last_name='Admin',
            )
            user.role = 'platform_admin'
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Successfully created platform admin: {email}'))
        else:
            self.stdout.write(self.style.WARNING(f'User {email} already exists'))

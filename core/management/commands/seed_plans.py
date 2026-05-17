from django.core.management.base import BaseCommand
from billing.models import Plan

class Command(BaseCommand):
    help = 'Cria os planos padrão do Wine IA (Free e Pro)'

    def handle(self, *args, **options):
        # Free Plan
        free_plan, created = Plan.objects.get_or_create(
            name='Free',
            defaults={
                'price_monthly': 0.00,
                'token_limit': 10000,
                'max_agents': 1,
                'max_students': 10
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Plano Free criado com limite de {free_plan.token_limit} tokens.'))
        else:
            self.stdout.write(f'Plano Free já existe.')

        # Pro Plan
        pro_plan, created = Plan.objects.get_or_create(
            name='Pro',
            defaults={
                'price_monthly': 99.00,
                'token_limit': 1000000,
                'max_agents': -1,
                'max_students': -1
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Plano Pro criado.'))
        else:
            self.stdout.write(f'Plano Pro já existe.')

        self.stdout.write(self.style.SUCCESS('Seed de Planos concluído!'))

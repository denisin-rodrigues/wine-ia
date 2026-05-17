from django.views.generic import View
from django.shortcuts import redirect
from django.contrib import messages
from core.permissions import IsSchoolAdminMixin
from .models import Plan, Subscription

class CheckoutMockView(IsSchoolAdminMixin, View):
    def post(self, request, *args, **kwargs):
        school = request.current_school
        
        # Get Pro Plan
        pro_plan = Plan.objects.filter(name='Pro').first()
        if not pro_plan:
            messages.error(request, "Plano Pro não configurado no sistema.")
            return redirect('web:pricing')
            
        subscription = Subscription.objects.filter(school=school).first()
        if subscription:
            subscription.plan = pro_plan
            subscription.save()
            messages.success(request, "🎉 Upgrade para o Plano Pro realizado com sucesso! (Mock Checkout)")
        else:
            Subscription.objects.create(
                school=school,
                plan=pro_plan,
                status='active'
            )
            messages.success(request, "🎉 Assinatura Pro ativada com sucesso! (Mock Checkout)")
            
        return redirect('schools:dashboard')


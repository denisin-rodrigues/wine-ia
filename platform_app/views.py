from django.views.generic import TemplateView
from core.permissions import IsPlatformAdminMixin
from schools.models import School
from enrollments.models import Enrollment
from billing.models import Subscription, TokenUsageLog
from django.db.models import Sum

class PlatformDashboardView(IsPlatformAdminMixin, TemplateView):
    template_name = 'platform/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        context['total_schools'] = School.objects.filter(status='active').count()
        context['total_students'] = Enrollment.objects.filter(is_active=True).values('student').distinct().count()
        
        # Calculate Mock MRR (Monthly Recurring Revenue)
        pro_subs = Subscription.objects.filter(status='active', plan__name='Pro').count()
        context['mrr'] = pro_subs * 99.00
        
        # Calculate Global Token Usage
        context['global_tokens'] = TokenUsageLog.objects.aggregate(total=Sum('tokens_used'))['total'] or 0
        
        return context

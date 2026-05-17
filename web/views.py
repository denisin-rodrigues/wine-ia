from django.views.generic import TemplateView

class LandingPageView(TemplateView):
    template_name = 'web/landing.html'

class PricingView(TemplateView):
    template_name = 'web/pricing.html'

class TermsView(TemplateView):
    template_name = 'web/terms.html'

class PrivacyPolicyView(TemplateView):
    template_name = 'web/privacy.html'

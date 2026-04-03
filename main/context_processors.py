from customDashboard.models import SiteSetting, AboutSection

def global_data(request):
    return {
        'site_settings': SiteSetting.objects.first(),
        'about': AboutSection.objects.first(),
    }
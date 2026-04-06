from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home, name='home'),

    path('services/', views.services_page, name='services'),
    path('about/', views.about_page, name='about'),
    path('booking/', views.booking_create, name='booking'),

    path('package/', views.package_page, name='package'),
    path('package/<int:id>/', views.package_detail, name='package_detail'),
    path('package/booking/', views.package_booking, name='package_booking'),

    path('blog/', views.blog_page, name='blog_page'),
    path('blog/<int:blog_id>/', views.blog_detail, name='blog_detail'),

    path('contact/', views.contact, name='contact'),

    path('features/', views.features_page, name="features_page"),

    path('testimonial/', views.testimonial_page, name='testimonials'),

    path('cars/', views.car, name='cars'),  
]
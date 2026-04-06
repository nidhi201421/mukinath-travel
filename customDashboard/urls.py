from django.urls import path 
from .views import *
from . import views

app_name = 'customDashboard'

urlpatterns=[
   
   #Intial Dashboard direct 
#    path('createHeroSection', createHeroSection, name="createHeroSection"),



    # User login and logout
    path('', login, name="login"),
    path('logout/', logout, name="logout"), 
    
    # Password Change and Forgot Password
    path("changePassword/", changePassword, name="changePassword"),
    path('forgotPassword/', forgot_password, name="forgotPassword"),
    path('verifyOtp/', verify_otp, name="verifyOtp"),
    path('resetPassword/', reset_password, name="resetPassword"),

    #Profile
    path('viewProfile/',viewProfile, name="viewProfile"),
    path('editProfile/',editProfile, name="editProfile"),

    # SITE
    path('dashboard/site/', views.site_list, name='site_list'),
    path('dashboard/site/delete/<int:id>/', views.site_delete, name='site_delete'),

    # HERO
    path('dashboard/hero/', views.hero_list, name='hero_list'),
    path('dashboard/hero/delete/<int:id>/', views.hero_delete, name='hero_delete'),

    # ABOUT
    path('dashboard/about/', views.about_list, name='about_list'),
    path('dashboard/about/delete/<int:id>/', views.about_delete, name='about_delete'),

    # CATEGORY
    path('dashboard/category/', views.category_list, name='category_list'),
    path('dashboard/category/delete/<int:id>/', views.category_delete, name='category_delete'),

    # BOOKING
    path('dashboard/booking/', views.booking_list, name='booking_list'),
    path('dashboard/booking/delete/<int:id>/', views.booking_delete, name='booking_delete'),

    # PACKAGE BOOKING
    path('dashboard/package-booking/', views.package_booking_list, name='package_booking_list'),
    path('dashboard/package-booking/delete/<int:id>/', views.package_booking_delete, name='package_booking_delete'),

    # COUNTER
    path('dashboard/counter/', views.counter_list, name='counter_list'),
    path('dashboard/counter/delete/<int:id>/', views.counter_delete, name='counter_delete'),

    # TESTIMONIAL
    path('dashboard/testimonial/', views.testimonial_list, name='testimonial_list'),
    path('dashboard/testimonial/delete/<int:id>/', views.testimonial_delete, name='testimonial_delete'),

    # FEATURE
    path('dashboard/feature/', views.feature_list, name='feature_list'),
    path('dashboard/feature/delete/<int:id>/', views.feature_delete, name='feature_delete'),

    # CONTACT
    path('dashboard/contact/', views.contact_list, name='contact_list'),
    path('contact/view/<int:id>/', views.contact_view, name='contact_view'),
    path('dashboard/contact/delete/<int:id>/', views.contact_delete, name='contact_delete'),

    # BRANCH
    path('dashboard/branch/', views.branch_list, name='branch_list'),
    path('dashboard/branch/delete/<int:id>/', views.branch_delete, name='branch_delete'),

    # ---------------- CAR ----------------
    path('dashboard/cars/', views.car_list, name='car_list'),
    path('dashboard/cars/delete/<int:id>/', views.car_delete, name='car_delete'),

    # ---------------- PACKAGE ----------------
    path('dashboard/packages/', views.package_list, name='package_list'),
    path('dashboard/packages/delete/<int:id>/', views.package_delete, name='package_delete'),

    # ---------------- BLOG ----------------
    path('dashboard/blogs/', views.blog_list, name='blog_list'),
    path('dashboard/blogs/delete/<int:id>/', views.blog_delete, name='blog_delete'),

    # ---------------- SERVICE ----------------
    path('dashboard/services/', views.service_list, name='service_list'),
    path('dashboard/services/delete/<int:id>/', views.service_delete, name='service_delete'),
]
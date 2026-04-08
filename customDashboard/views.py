from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as login_user, logout as logout_user, update_session_auth_hash, get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from customDashboard.forms import  UserProfileForm
import random
from datetime import datetime, timedelta
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse


# Create your views here.


# Intial Dashboard Views 
# def createHeroSection(request):
#     return render(request, 'dashboard/hero/heroSection.html')


# User login 
def login(request):
    if request.method =="POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login_user(request, user)
            return redirect('customDashboard:hero_list')
        else:
            messages.error(request, "Invalid Username or Password")
            return redirect('customDashboard:login')
    return render(request, 'dashboard/login.html')

    
# User Logout 
def logout(request):
    logout_user(request)
    return redirect('customDashboard:login')

# ChangePassword 
@login_required
def changePassword(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()

            # IMPORTANT: Keep user logged in after password change
            update_session_auth_hash(request, user)

            messages.success(request, "Your password was updated successfully.")
            return redirect("customDashboard:changePassword")  # or redirect to dashboard

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        form = PasswordChangeForm(request.user)

    return render(request, "dashboard/change_pass.html", {"form": form})


User = get_user_model()

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")

        try:
            user = User.objects.get(email=email)

            otp = random.randint(100000, 999999)

            request.session['reset_email'] = email
            request.session['reset_otp'] = str(otp)
            request.session['otp_expiry'] = (
                datetime.now() + timedelta(minutes=5)
            ).strftime('%Y-%m-%d %H:%M:%S')

            subject = "Password Reset OTP"
            message = f""" 
                      Hello {user.username},
                      Your OTP is: {otp}
                      Valid for 5 minutes."""

            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )

            messages.success(request, "OTP sent to your email.")
            return redirect('verifyOtp')

        except User.DoesNotExist:
            messages.error(request, "Email not registered.")

    return render(request, "dashboard/forgot_password.html")


def verify_otp(request):
    email = request.session.get('reset_email')
    stored_otp = request.session.get('reset_otp')
    expiry = request.session.get('otp_expiry')

    if not email:
        return redirect('forgotPassword')

    if request.method == "POST":
        entered_otp = request.POST.get("otp")

        if not stored_otp:
            messages.error(request, "Session expired.")
            return redirect('forgotPassword')

        expiry_time = datetime.strptime(expiry, '%Y-%m-%d %H:%M:%S')
        if datetime.now() > expiry_time:
            messages.error(request, "OTP expired.")
            return redirect('forgotPassword')

        if entered_otp == stored_otp:
            return redirect('resetPassword')
        else:
            messages.error(request, "Invalid OTP.")

    return render(request, "dashboard/verify_otp.html", {"email": email})


def reset_password(request):
    email = request.session.get('reset_email')

    if not email:
        return redirect('forgotPassword')

    if request.method == "POST":
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('resetPassword')

        user = User.objects.get(email=email)
        user.set_password(password)
        user.save()

        request.session.flush()

        messages.success(request, "Password reset successful.")
        return redirect('customDashboard:login')

    return render(request, "dashboard/reset_password.html")


# Profile 
@login_required
def viewProfile(request):
    return render(request, 'dashboard/profile/profileView.html', {'user':request.user})


@login_required
def editProfile(request):
    if request.method == "POST":
        form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('customDashboard:viewProfile')

    else:
        form = UserProfileForm(instance=request.user)

    return render(request, 'dashboard/profile/editProfile.html', {'form': form})


from .models import Car, Package, Blog, PackageBooking, Service, SiteSetting
from .forms import CarForm, PackageForm, BlogForm, ServiceForm, SiteSettingForm, HeroSectionForm, AboutSectionForm, VehicleCategoryForm, BookingForm, CounterForm, TestimonialForm, FeatureForm, ContactMessageForm, BranchForm

from .forms import *

# ================= SITE SETTING =================

def site_list(request):
    site = SiteSetting.objects.first()  
    if request.method == 'POST':
     setting_id = request.POST.get('setting_id')
     if setting_id:
      site_instance = get_object_or_404(SiteSetting, id=setting_id)
      form = SiteSettingForm(request.POST, request.FILES, instance=site_instance)
     else:
      form = SiteSettingForm(request.POST, request.FILES)
        
     if form.is_valid():
            form.save()
            messages.success(request, "Site settings saved successfully!")
            return redirect('customDashboard:site_list')
     else:
            messages.error(request, "Failed to save site settings. Check the form.")
    else:
       form = SiteSettingForm(instance=site)

    context = {
        'settings': [site] if site else [],
        'form': form
    }
    return render(request, 'backend/site_settings.html', context)


def site_delete(request, id):
    obj = get_object_or_404(SiteSetting, id=id)
    obj.delete()
    messages.success(request, "Site setting deleted successfully!")
    return redirect('customDashboard:site_list')


# ================= HERO =================
def hero_list(request):
    heroes = HeroSection.objects.all()
    form = HeroSectionForm()

    # CREATE
    if request.method == 'POST' and 'create' in request.POST:
        form = HeroSectionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('customDashboard:hero_list')

    # UPDATE
    if request.method == 'POST' and 'update' in request.POST:
        hero_id = request.POST.get('hero_id')
        hero = get_object_or_404(HeroSection, id=hero_id)
        form = HeroSectionForm(request.POST, request.FILES, instance=hero)
        if form.is_valid():
            form.save()
            return redirect('customDashboard:hero_list')

    return render(request, 'dashboard/hero/heroSection.html', {
        'data': heroes,
        'form': form
    })

# DELETE
def hero_delete(request, id):
    obj = get_object_or_404(HeroSection, id=id)
    obj.delete()
    messages.success(request, "Hero section deleted successfully!")
    return redirect('customDashboard:hero_list')


# ================= ABOUT =================

def about_list(request):
    heroes= HeroSection.objects.first()
    data = AboutSection.objects.all().order_by('-id')

    if request.method == 'POST':
        about_id = request.POST.get('about_id')
        if about_id:  # Update existing
            instance = get_object_or_404(AboutSection, id=about_id)
            form = AboutSectionForm(request.POST, request.FILES, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "About Section updated successfully!")
                return redirect(reverse('customDashboard:about_list'))
            else:
                messages.error(request, "Failed to update About Section. Check the form.")
        else:  
            form = AboutSectionForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "About Section created successfully!")
                return redirect(reverse('customDashboard:about_list'))
            else:
                messages.error(request, "Failed to create About Section. Check the form.")
    else:
        form = AboutSectionForm()

    context = {
        'heroes': heroes,
        'data': data,
        'form': form
    }
    return render(request, 'backend/about.html', context)


def about_delete(request, id):
    instance = get_object_or_404(AboutSection, id=id)
    instance.delete()
    messages.success(request, "About Section deleted successfully!")
    return redirect('customDashboard:about_list')

# ================= VEHICLE CATEGORY =================
def category_list(request):
    data = VehicleCategory.objects.all()

    if request.method == 'POST':
        category_id = request.POST.get('category_id')
        if category_id:  # Update existing
            category = get_object_or_404(VehicleCategory, id=category_id)
            form = VehicleCategoryForm(request.POST, instance=category)
            if form.is_valid():
                form.save()
                messages.success(request, "Category updated successfully!")
                return redirect('customDashboard:category_list')
            else:
                messages.error(request, "Failed to update category. Check the form.")
        else:
            form = VehicleCategoryForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Category created successfully!")
                return redirect('customDashboard:category_list')
            else:
                messages.error(request, "Failed to create category. Check the form.")
    else:
        form = VehicleCategoryForm()

    context = {
    'categories': data,
    'form': form

    }            
    return render(request, 'backend/vehicle_category.html', context)


def category_delete(request, id):
    obj = get_object_or_404(VehicleCategory, id=id)
    obj.delete()
    return redirect('customDashboard:category_list')


# ================= BOOKING =================
def booking_list(request):
    bookings = Booking.objects.all()
    return render(request, 'backend/bookings.html', {'bookings': bookings})

def booking_delete(request, id):
    obj = get_object_or_404(Booking, id=id)
    obj.delete()
    return redirect('customDashboard:booking_list')


# ================= PACKAGE BOOKING =================
def package_booking_list(request):
    bookings = PackageBooking.objects.all()
    return render(request, 'backend/packages_bookings.html', {'bookings': bookings})

def package_booking_delete(request, id):
    obj = get_object_or_404(PackageBooking, id=id)
    obj.delete()
    return redirect('customDashboard:package_booking_list')


# ================= COUNTER =================
def counter_list(request):
    counters = Counter.objects.all()
    form = CounterForm()
    if request.method == 'POST' and 'create' in request.POST:
        form = CounterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customDashboard:counter_list')
    if request.method == 'POST' and 'update' in request.POST:
        counter_id = request.POST.get('counter_id')
        counter = get_object_or_404(Counter, id=counter_id)
        form = CounterForm(request.POST, instance=counter)
        if form.is_valid():
            form.save()
            return redirect('customDashboard:counter_list')
    return render(request, 'backend/counters.html', {'counters': counters, 'form': form})


def counter_delete(request, id):
    obj = get_object_or_404(Counter, id=id)
    obj.delete()
    return redirect('customDashboard:counter_list')


# ================= TESTIMONIAL =================
def testimonial_list(request):
    testimonials = Testimonial.objects.all()
    form = TestimonialForm()
    if request.method == 'POST' and 'create' in request.POST:
        form = TestimonialForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('customDashboard:testimonial_list')
    if request.method == 'POST' and 'update' in request.POST:
        testimonial_id = request.POST.get('testimonial_id')
        testimonial = get_object_or_404(Testimonial, id=testimonial_id)
        form = TestimonialForm(request.POST, request.FILES, instance=testimonial)
        if form.is_valid():
            form.save()
            return redirect('customDashboard:testimonial_list')
    return render(request, 'backend/testimonials.html', {'testimonials': testimonials, 'form': form})



def testimonial_delete(request, id):
    obj = get_object_or_404(Testimonial, id=id)
    obj.delete()
    return redirect('customDashboard:testimonial_list')


# ================= FEATURE =================
def feature_list(request):
    features = Feature.objects.all()
    
    if request.method == 'POST':
        feature_id = request.POST.get('feature_id')
        if feature_id:  # Update existing
            instance = get_object_or_404(Feature, id=feature_id)
            form = FeatureForm(request.POST, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "Feature updated successfully!")
                return redirect('customDashboard:feature_list')
            else:
                messages.error(request, "Failed to update feature. Check the form.")
        else:  
            form = FeatureForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Feature created successfully!")
                return redirect('customDashboard:feature_list')
            else:
                messages.error(request, "Failed to create feature. Check the form.")
    else:
        form = FeatureForm()

    context = {
        'features': features,
        'form': form
    }

    return render(request, 'backend/features.html', context)

def feature_delete(request, id):
    obj = get_object_or_404(Feature, id=id)
    obj.delete()
    return redirect('customDashboard:feature_list')


# ================= CONTACT =================
def contact_list(request):
    messages = ContactMessage.objects.all()
    return render(request, 'backend/contacts.html', {'messages': messages})

def contact_view(request, id):
    message = get_object_or_404(ContactMessage, id=id)
    return render(request, 'backend/contacts.html', {'message': message})

def contact_delete(request, id):
    obj = get_object_or_404(ContactMessage, id=id)
    obj.delete()
    return redirect('customDashboard:contact_list')


# ================= BRANCH =================
def branch_list(request):
    branches = Branch.objects.all()
    
    if request.method == 'POST':
        branch_id = request.POST.get('branch_id')
        if branch_id:  # Update existing
            instance = get_object_or_404(Branch, id=branch_id)
            form = BranchForm(request.POST, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "Branch updated successfully!")
                return redirect('customDashboard:branch_list')
            else:
                messages.error(request, "Failed to update branch. Check the form.")
        else:  
            form = BranchForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Branch created successfully!")
                return redirect('customDashboard:branch_list')
            else:
                messages.error(request, "Failed to create branch. Check the form.")
    else:
        form = BranchForm()

    context = {
        'branches': branches,
        'form': form
    }
    return render(request, 'backend/branches.html', context)

def branch_delete(request, id):
    obj = get_object_or_404(Branch, id=id)
    obj.delete()
    return redirect('customDashboard:branch_list')


# ------------------ CAR CRUD ------------------

def car_list(request):
    cars = Car.objects.all().order_by('order')
    form = CarForm()

    # CREATE
    if request.method == 'POST':
        car_id = request.POST.get('car_id')

        # CREATE
        if 'create' in request.POST:
            form = CarForm(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                messages.success(request, "Car added successfully!")
                return redirect('customDashboard:car_list')
            else:
                print(form.errors)
                messages.error(request, "Failed to add car. Check the form.")

    # UPDATE
    elif 'update' in request.POST:
        car = get_object_or_404(Car, id=car_id)
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, "Car updated successfully!")
            return redirect('customDashboard:car_list')
        else:
            print(form.errors)
            messages.error(request, "Failed to update car. Check the form.")

    context = {
        'cars': cars,
        'form': form
    }
    return render(request, 'backend/cars.html', context)


def car_delete(request, id):
    car = get_object_or_404(Car, id=id)
    car.delete()
    messages.success(request, "Car deleted successfully!")
    return redirect('customDashboard:car_list')


# ------------------ PACKAGE CRUD ------------------

def package_list(request):
    packages = Package.objects.all()
    
    form = PackageForm()
    if request.method == 'POST' and 'create' in request.POST:
        form = PackageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Package added successfully!")
            return redirect('customDashboard:package_list')
        else:
            messages.error(request, "Failed to add package. Check the form.")
    if request.method == 'POST' and 'update' in request.POST:
        package_id = request.POST.get('package_id')
        package = get_object_or_404(Package, id=package_id)
        form = PackageForm(request.POST, request.FILES, instance=package)
        if form.is_valid():
            form.save()
            messages.success(request, "Package updated successfully!")
            return redirect('customDashboard:package_list')
        else:
            messages.error(request, "Failed to update package. Check the form.")

    context = {
        'packages': packages,
        'form': form
    }
    return render(request, 'backend/packages.html', context)

def package_delete(request, id):
    package = get_object_or_404(Package, id=id)
    package.delete()
    messages.success(request, "Package deleted successfully!")
    return redirect('customDashboard:package_list')


# ------------------ BLOG CRUD ------------------

def blog_list(request):
    blogs = Blog.objects.all()

    if request.method == 'POST':
        blog_id = request.POST.get('blog_id')
        if blog_id:  # Update existing
            instance = get_object_or_404(Blog, id=blog_id)
            form = BlogForm(request.POST, request.FILES, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "Blog updated successfully!")
                return redirect('customDashboard:blog_list')
            else:
                messages.error(request, "Failed to update blog. Check the form.")
        else:  
            form = BlogForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "Blog created successfully!")
                return redirect('customDashboard:blog_list')
            else:
                messages.error(request, "Failed to create blog. Check the form.")
    else:
        form = BlogForm()

    context = {
        'blogs': blogs,
        'form': form
    }
    return render(request, 'backend/blog.html', context)

def blog_delete(request, id):
    blog = get_object_or_404(Blog, id=id)
    blog.delete()
    messages.success(request, "Blog deleted successfully!")
    return redirect('customDashboard:blog_list')


# ------------------ SERVICE CRUD ------------------

def service_list(request):
    services = Service.objects.all()

    if request.method == 'POST':
        service_id = request.POST.get('service_id')
        if service_id:  # Update existing
            instance = get_object_or_404(Service, id=service_id)
            form = ServiceForm(request.POST, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, "Service updated successfully!")
                return redirect('customDashboard:service_list')
            else:
                messages.error(request, "Failed to update service. Check the form.")
        else:  
            form = ServiceForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Service created successfully!")
                return redirect('customDashboard:service_list')
            else:
                messages.error(request, "Failed to create service. Check the form.")
    else:
        form = ServiceForm()

    context = {
        'services': services,
        'form': form
    }
    return render(request, 'backend/services.html', context)
      

def service_delete(request, id):
    service = get_object_or_404(Service, id=id)
    service.delete()
    messages.success(request, "Service deleted successfully!")
    return redirect('customDashboard:service_list')
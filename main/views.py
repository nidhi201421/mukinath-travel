from importlib.resources import Package

from django.shortcuts import render, get_object_or_404, redirect
from customDashboard.models import *
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

def home(request):
    hero_sections = HeroSection.objects.filter(page='home', is_active=True)
    cars = Car.objects.all()
    book = Booking.objects.all()
    packages = Package.objects.all()[:3]
    counters= Counter.objects.all()
    features = Feature.objects.all().order_by('position')
    services = Service.objects.all()[:3]
    blogs = Blog.objects.all().order_by('-created_at')[:3]
    testimonials = Testimonial.objects.all()
    for t in testimonials:
     t.full_stars = range(t.rating)
     t.empty_stars = range(5 - t.rating)
    site = SiteSetting.objects.first()

    context = {
        'hero_sections': hero_sections,
        'cars': cars,
        'book':book,
        'packages': packages,
        'counters':counters,
        'features': features,
        'services': services,
        'blogs': blogs,
        'testimonials': testimonials,
        'site': site,
    }
    return render(request, 'frontend/index.html', context)


def about_page(request):
    hero= HeroSection.objects.filter(page='about', is_active=True).first()
    cars = Car.objects.all()
    about= AboutSection.objects.first()
    counters= Counter.objects.all()
    site= SiteSetting.objects.first()
    return render(request, 'frontend/about.html', {'hero':hero,'cars': cars,'about': about,'counters':counters,'site':site})


def booking_create(request):
    if request.method == 'POST':
        car_id = request.POST.get('car')
        if not car_id:
            messages.error(request, "Please select a car.")
            return redirect('main:home')

        try:
            car = Car.objects.get(id=car_id)
        except Car.DoesNotExist:
            messages.error(request, "Selected car does not exist.")
            return redirect('main:home')

        # required fields
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        pickup_location = request.POST.get('pickup_location')
        dropoff_location = request.POST.get('dropoff_location')
        pickup_date = request.POST.get('pickup_date')
        return_date = request.POST.get('return_date')
        message = request.POST.get('message', '')

        if not all([full_name, email, phone, pickup_location, dropoff_location, pickup_date, return_date]):
            messages.error(request, "Please fill in all required fields.")
            return redirect('main:home')

        Booking.objects.create(
            car=car,
            full_name=full_name,
            email=email,
            phone=phone,
            pickup_location=pickup_location,
            dropoff_location=dropoff_location,
            pickup_date=pickup_date,
            return_date=return_date,
            message=message
        )

        # Send email to admin
        subject = f'New Car Booking by {full_name}'
        body = f"""
        You have a new car booking:

        Name: {full_name}
        Email: {email}
        Phone: {phone}
        Car ID: {car_id}
        Pickup: {pickup_location}
        Dropoff: {dropoff_location}
        Pickup Date: {pickup_date}
        Return Date: {return_date}
        Message: {message}
        """
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, ['n1348256@gmail.com'])
        messages.success(request, "Booking created!")
        return redirect('main:home')
    return redirect('main:home')

def services_page(request):
    hero= HeroSection.objects.filter(page='services', is_active=True).first()
    cars = Car.objects.all()
    services = Service.objects.all()
    counters = Counter.objects.all()
    testimonials = Testimonial.objects.all()
    for t in testimonials:
        t.full_stars = range(t.rating)
        t.empty_stars = range(5 - t.rating)
        
    site = SiteSetting.objects.first()
    
    context = {
        'hero':hero,
        'cars': cars,
        'page_title': 'Service',
        'page_description': 'Explore the services we offer for your car rental needs.',
        'testimonial_intro': 'Hear what our clients have to say about us!',
        'services': services,
        'counters': counters,
        'testimonials': testimonials,
        'site': site,
    }
    return render(request, 'frontend/service.html', context)


def blog_page(request):
    hero= HeroSection.objects.filter(page='blog_page', is_active=True).first()
    cars = Car.objects.all()
    blogs = Blog.objects.all().order_by('-created_at')
    counters = Counter.objects.all()
    site = SiteSetting.objects.first()
    
    context = {
        'hero':hero,
        'cars': cars,
        'page_title': 'Blog',
        'page_description': 'Check out our latest blogs and articles about Car rentals.',
        'blogs': blogs,
        'counters': counters,
        'site': site,
    }
    return render(request, 'frontend/blog.html', context)


def blog_detail(request, blog_id):
    cars = Car.objects.all()
    blog = get_object_or_404(Blog, id=blog_id)
    related_blogs = Blog.objects.exclude(id=blog.id).order_by('-created_at')[:3]
    return render(request, 'frontend/blog_detail.html', {'blog': blog, 'cars': cars, 'related_blogs': related_blogs})


def contact(request):
    hero= HeroSection.objects.filter(page='contact', is_active=True).first()
    cars = Car.objects.all()
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
            phone=request.POST.get('phone')
        )

        messages.success(request, "Your message has been sent successfully!")

        return redirect('main:contact')
    

    return render(request, 'frontend/contact.html', {
        'hero':hero,
        'cars': cars,
        'site_settings': SiteSetting.objects.first(),
        'branches': Branch.objects.all(),
        'page_title': 'Contact Us',
        'page_description': 'Get in touch with us via phone, email, or visit our branches.',
    })


def features_page(request):
    cars = Car.objects.all()
    features = Feature.objects.all().order_by('position')
    counters = Counter.objects.all().order_by('order')
    banner = SiteSetting.objects.first()  # or filter by page

    context = {
        'cars': cars,
        'features': features,
        'counters': counters,
        'banner': banner,
        'page_title': 'Our Features',
        'page_description': 'Check out the main features we offer for our clients.',
    }
    return render(request, 'frontend/features.html', context)

def testimonial_page(request):
    cars = Car.objects.all()
    testimonials = Testimonial.objects.all()
    context = {
        'testimonials': testimonials,
        'cars': cars,
        'page_title': 'Our Testimonials',
        'page_description': 'What our clients say about us.',
    }
    return render(request, 'frontend/testimonial.html', context)


def car(request):
    hero= HeroSection.objects.filter(page='cars', is_active=True).first()
    cars = Car.objects.all()
    site = SiteSetting.objects.first()

    context = {
        'hero':hero,
        'cars': cars,
        'site': site,
        'page_title': 'Our Car Categories',
        'page_description': 'Choose the car that fits your style and needs.',
    }
    return render(request, 'frontend/cars.html', context)

def package_page(request):
    hero= HeroSection.objects.filter(page='package', is_active=True).first()
    cars = Car.objects.all()
    packages = Package.objects.all()
    site = SiteSetting.objects.first()

    context = {
        'hero':hero,
        'cars': cars,
        'packages': packages,
        'site': site,
        'page_title': 'Our Rental Packages',
        'page_description': 'Explore our rental packages designed to fit your needs.',
    }
    return render(request, 'frontend/packages.html', context)

def package_detail(request, id):
    package = get_object_or_404(Package, id=id)

    return render(request, 'frontend/package_detail.html', {
        'package': package
    })

def package_booking(request):
    if request.method == "POST":
        package_id = request.POST.get('package_id')
        package = get_object_or_404(Package, id=package_id)

        # Get form data
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        pickup_location = request.POST.get('pickup_location')
        dropoff_location = request.POST.get('dropoff_location')
        pickup_date = request.POST.get('pickup_date')
        return_date = request.POST.get('return_date')
        people = request.POST.get('people')
        message_text = request.POST.get('message')

        # Save booking
        PackageBooking.objects.create(
            package=package,
            full_name=full_name,
            email=email,
            phone=phone,
            pickup_location=pickup_location,
            dropoff_location=dropoff_location,
            pickup_date=pickup_date,
            return_date=return_date,
            people=people,
            message=message_text,
        )

        # Send email to admin
        subject = f'New Package Booking by {full_name}'
        body = f"""
You have a new tour package booking:

Name: {full_name}
Email: {email}
Phone: {phone}
Package: {package.name}
People: {people}
Pickup: {pickup_location}
Dropoff: {dropoff_location}
Pickup Date: {pickup_date}
Return Date: {return_date}
Message: {message_text}
"""
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, ['n1348256@gmail.com'])

        messages.success(request, "Your tour package has been booked successfully!")
        return redirect('main:package_detail', id=package.id)

    return redirect('main:home')
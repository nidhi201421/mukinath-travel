from django.db import models
from django.contrib.auth.models import AbstractUser
from django_ckeditor_5.fields import CKEditor5Field
# Create your models here.

class CustomUser(AbstractUser):
    profile_photo=models.ImageField(upload_to='profile_photos/', null=True, blank=True)
    def __str__(self):
        return self.username


class SiteSetting(models.Model):
    site_name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to='logo/', null=True, blank=True)

    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()

    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    google_map_embed = models.TextField(blank=True)

    

    def __str__(self):
        return self.site_name
    


class HeroSection(models.Model):
    pages =[
        ('home','Home'),
        ('about','About'),
        ('cars','Cars'),
        ('packages','Packages'),
        ('services','Services'),
        ('blog_page','Blog_page'),
        ('contact','Contact')
    ]

    page=models.CharField(max_length=100,choices=pages,default='home')
    title = models.CharField(max_length=200)
    subtitle = CKEditor5Field(config_name='extends')
    

    background_image = models.ImageField(upload_to='hero/')
    
    button_text = models.CharField(max_length=50, blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    


class AboutSection(models.Model):
    title = models.CharField(max_length=200)
    description = CKEditor5Field(config_name='extends')

    image = models.ImageField(upload_to='about/')
    years_of_experience = models.PositiveIntegerField(default=0)

    mission = CKEditor5Field(config_name='extends')
    vision = CKEditor5Field(config_name='extends')

    extra_text = CKEditor5Field(config_name='extends')
    founder_name = models.CharField(max_length=100, blank=True)
    founder_position = models.CharField(max_length=100, blank=True)
    founder_image = models.ImageField(upload_to='founder/', blank=True, null=True)
    image_1 = models.ImageField(upload_to='about/', blank=True, null=True)
    image_2 = models.ImageField(upload_to='about/', blank=True, null=True)

    def __str__(self):
        return self.title




class VehicleCategory(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name
    
class Car(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='cars/', null=True, blank=True)
    review = models.DecimalField(max_digits=3, decimal_places=1, default=5.0)
    price_per_day = models.DecimalField(max_digits=8, decimal_places=2)
    seats = models.PositiveIntegerField()
    transmission = models.CharField(max_length=10, choices=(('AT','AT'),('MT','MT')))
    fuel_type = models.CharField(max_length=20)
    year = models.PositiveIntegerField()
    mileage = models.CharField(max_length=20)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name
    

class Package(models.Model):
    name = models.CharField(max_length=100)
    description = CKEditor5Field(config_name='extends')
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration = models.CharField(max_length=50, help_text="e.g. 3 Days / 5 Nights", null=True, blank=True)
    location = models.CharField(max_length=100,null=True, blank=True)
    people = models.CharField(max_length=50, help_text="e.g. 2-5 People",null=True, blank=True)

    image = models.ImageField(upload_to='packages/')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name   

class PackageBooking(models.Model):
    package = models.ForeignKey(Package, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    pickup_location = models.CharField(max_length=200)
    dropoff_location = models.CharField(max_length=200)

    pickup_date = models.DateField()
    return_date = models.DateField()

    people = models.IntegerField(default=1)
    message = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.package.name}"      


class Booking(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    pickup_location = models.CharField(max_length=255)
    dropoff_location = models.CharField(max_length=255)
    pickup_date = models.DateField()
    return_date = models.DateField()

    message = models.TextField(blank=True)

    status = models.CharField(max_length=20, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.car.name}"   
    


class Service(models.Model):
    icon = models.CharField(max_length=50)
    title = models.CharField(max_length=150)
    description = CKEditor5Field(config_name='extends')

    def __str__(self):
        return self.title




class Counter(models.Model):
    title = models.CharField(max_length=100)
    count = models.IntegerField()
    icon_class = models.CharField(max_length=100)
    suffix = models.CharField(max_length=10, blank=True, default='+')
    order = models.IntegerField(default=1)

    def __str__(self):
        return self.title




class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='testimonials/')
    rating = models.PositiveSmallIntegerField(default=5)
    message = CKEditor5Field(config_name='extends')

    def __str__(self):
        return self.name




class Blog(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)

    image = models.ImageField(upload_to='blog/')
    description = CKEditor5Field(config_name='extends')
    author = models.CharField(max_length=50)
    comments_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title 
    

class Feature(models.Model):
    title = models.CharField(max_length=200)
    description = CKEditor5Field(config_name='extends')
    icon_class = models.CharField(max_length=100, help_text="FontAwesome class, e.g., fa fa-trophy")
    position = models.IntegerField(default=1)  # For ordering left/right/top/bottom
    side = models.CharField(max_length=10, choices=(('left', 'Left'), ('right', 'Right')), default='left')

    def __str__(self):
        return self.title    




class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    phone = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Branch(models.Model):
    name = models.CharField(max_length=150)
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name        

              
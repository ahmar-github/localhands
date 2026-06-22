from django.db import models
from django.contrib.auth.models import User

CITY_CHOICES = [
    ('Sialkot', 'Sialkot'),
    ('Daska', 'Daska'),
    ('Gujranwala', 'Gujranwala'),
]

CATEGORY_CHOICES = [
    ('Maintenance', '🛠️ Home Maintenance (Plumbing, Electrical, Carpentry, Painting, AC Repair)'),
    ('Cleaning', '🧹 Cleaning Services (House Cleaning, Deep Cleaning, Carpet/Sofa Cleaning)'),
    ('Personal', '🧑‍🤝‍🧑 Personal Services (Home Tutoring, Babysitting, Elderly Care, Fitness Training)'),
    ('Technical', '💻 Technical Services (Mobile Repair, Computer Troubleshooting, CCTV Installation)'),
    ('Logistics', '📦 Logistics & Moving (Packers and Movers, Delivery Help)'),
    ('Outdoor', '🌱 Outdoor Services (Gardening, Pest Control, Car Wash)'),
]

class Profile(models.Model):
    # Simplified role options as requested
    ROLE_CHOICES = [
        ('PROVIDER', 'Provider'),
        ('SEEKER', 'Seeker'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    location = models.CharField(max_length=50, choices=CITY_CHOICES, default='Sialkot')

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"


class Job(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Maintenance')
    location = models.CharField(max_length=50, choices=CITY_CHOICES, default='Sialkot')
    budget = models.DecimalField(max_digits=10, decimal_places=2, help_text="Rate per hour")
    contact_number = models.CharField(max_length=15, default="", help_text="Format: 03XXXXXXXXX")
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posted_jobs')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
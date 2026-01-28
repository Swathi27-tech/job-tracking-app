from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('Applied' , 'Applied'),
        ('Interview', 'Interview'),
        ('Selected', 'Selected'),
        ('Rejected' , 'Rejected')
    ]

    user = models.ForeignKey(User , on_delete = models.CASCADE)
    company_name = models.CharField(max_length = 100)
    role = models.CharField(max_length = 100)
    status = models.CharField(max_length = 20 , choices = STATUS_CHOICES)
    applied_date = models.DateField()

    def __str__(self):
        return self.company_name


from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    floor = models.CharField(max_length=20)
    def __str__(self):
        return self.name


class Equipment(models.Model):
    
    STATUS_CHOICES = [
        ("Available", "Available"),
        ("In_use", "In Use"),
        ("Maintenance", "Maintenance"),
        ("Out_of_service", "Out of Service"),
        ("Retired", "Retired"),
    ]
    
    CATEGORY_CHOICES = [
        ("Ventilator", "Ventilator"),
        ("ECG", "ECG"),
        ("Defibrillator", "Defibrillator"),
        ("Infusion_pump", "Infusion Pump"),
        ("Patient_monitor", "Patient Monitor"),
        ("Ultrasound", "Ultrasound"),
        ("Anaesthesia_machine", "Anesthesia Machine"),
        ("Other", "Other"),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    manufacturer = models.CharField(max_length=100)
    model_number = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="equipment")
    purchase_date = models.DateField()
    last_maintenance = models.DateField()
    next_maintenance = models.DateField()
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="Available")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def clean(self):
        if self.purchase_date > timezone.now().date():
            raise ValidationError("Purchase date cannot be in the future.")
        if self.next_maintenance < self.last_maintenance:
            raise ValidationError("Next maintenance date cannot be before the last maintenance date.")

    def __str__(self):
        return f"{self.name} ({self.serial_number})"
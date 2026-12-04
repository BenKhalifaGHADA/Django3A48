from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError #l'exception est e=élevé quand une donnée est invalide 
from django.core.validators import MinLengthValidator, RegexValidator #validators pret à utiliser et fournis par django
from django.utils import timezone 

class User(AbstractUser):
    pass

class Speciality(models.Model):
    name=models.CharField(max_length=100, unique=True)
    def __str__(self):
      return self.name
    
class Doctor(User):
    licence_number=models.CharField(
        max_length=6,
        unique=True,
        validators=[ MinLengthValidator(6)]
    )
    specialities=models.ManyToManyField(Speciality,related_name='doctors',blank=True)
    class Meta:
        verbose_name = "médecin"
        verbose_name_plural = "médecins"
 
    def __str__(self):
        return f"Dr {self.last_name} {self.first_name}"

def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("The date must be in the past.")

    
class Patient(User):
    national_id=models.CharField(
        max_length=8,
        unique=True, 
        validators=[RegexValidator(r'^\d{8}$', message='National ID must be 8 digits')]

    )

    phone=models.CharField(
        max_length=10,
        validators=[RegexValidator(r'^\d{10}$', message='Phone number must be 10 digits')]
    )

    #birth_date=models.DateField(validators=[validate_past_date])
    birth_date=models.DateField(validators=[])
    def clean(self): #méthode 2
        super().clean()
        if self.birth_date and self.birth_date >= timezone.localdate():
            raise ValidationError({'birth_date': "The date must be in the past."})

    class Meta:
        verbose_name = "patient"
        verbose_name_plural = "patients"
 
    def __str__(self):
        return f"{self.last_name} {self.first_name}"

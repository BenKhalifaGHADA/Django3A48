from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.urls import reverse
# Create your models here.

class Appointment(models.Model):
    reason=models.TextField()
    prescription=models.FileField(
        upload_to='prescriptions/', blank=True, null=True,validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )

    class Status(models.TextChoices):
        PENDING= 'PENDING', 'En attente'
        ACCEPTED= 'ACCEPTED', 'Accepté'
        REJECTED= 'REJECTED', 'Rejeté'
    status=models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)

    duration=models.PositiveBigIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    doctor=models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    patient=models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')

    appointment_date=models.DateTimeField()
    #méthode clean ()
    def clean(self):
        super().clean()
        if self.appointment_date and self.appointment_date <= timezone.now():
            raise ValidationError({'appointment_date': "The appointment date must be in the future."})
    class Meta:
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
        ordering=['appointment_date']
        constraints=[
            models.UniqueConstraint(fields=['doctor', 'patient', 'appointment_date'], name='unique_appointment_per_patient_per_doctor_per_date',)
        ]
    def __str__(self):
        return f"{self.patient} avec {self.doctor} le {self.appointment_date}"
 
    
    def get_absolute_url(self):
        return reverse('detail_rdv_generique', args=[self.pk])

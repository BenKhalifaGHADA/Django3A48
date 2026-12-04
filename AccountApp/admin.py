from django.contrib import admin
from django.utils import timezone

# Register your models here.
from datetime import timedelta

from django.contrib.auth.admin import UserAdmin
from .models import Doctor , Patient, Speciality, User
# Register your models here.@admin.register(User)
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Formulaire de création : username + mot de passe (haché) + identité
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            "classes": ("wide",),
            "fields": ("first_name", "last_name", "email"),
        }),
    )
@admin.register(Speciality)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'licence_number',)
    list_filter = ('specialities',)
    search_fields = ('licence_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Médecin", {"fields": ("licence_number", "specialities")}),
    )
    
    list_per_page = 20
 
    def get_readonly_fields(self, request, obj=None):
        return ('license_number',) if obj else ()
 
    
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )
    # Pour aller plus loin
    list_per_page = 20
 
    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()



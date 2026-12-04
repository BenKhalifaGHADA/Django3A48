from django.contrib import admin
from django.utils import timezone
from .models import Appointment
# Register your models here.
from datetime import timedelta

class AppointmentInline(admin.StackedInline):
    """ Historique des rendez-vous , 
    affiché dans la fiche patient """
    model=Appointment
    extra=0
    fields=('doctor','appointment_date','duration','status',
            'reason','prescription')
    ordering=('-appointment_date')

class DateRangeFilter(admin.SimpleListFilter):
    title="date du rendez-vous"
    #admin/AppointmentApp/appointment/?periode=today
    parameter_name='periode'
    def lookups(self,request,model_admin):
        return (
            ('today',"Aujourd'hui"),
            ('week',"Cette semaine"),
            ('upcoming',"à venir"),
        )
    def queryset(self, request, queryset):
        today=timezone.localdate()
        if self.value=='today':
            return queryset.filter(appointment_date__date=today)
        if self.value=='week':
            debut=today-timedelta(days=today.weekday) ##lundi
            fin=debut+timedelta(days=6) ##Dimanche
            return queryset.filter(appointment_date__date__range=(debut,fin))
        if self.value=='upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
            #gt == grether then  
         
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient', 'duration', 'status')
    list_filter = ('status', 'doctor', DateRangeFilter)
    search_fields = (
        'patient__last_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__license_number',
    )
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
           ("Participants", {"fields": ("doctor", "patient")}),
           ("Planification", {"fields": ("appointment_date","status")}),
           ("Dossier", {"fields": ("reason", "prescription")}),
           ("Suivi", {"fields": ("created_at", "updated_at")}),
       )
    actions = ['confirm_appointments', 'cancel_appointments']
    autocomplete_fields = ('doctor', 'patient')
    list_per_page = 20

    @admin.action(description="Confirmer les rendez-vous sélectionnés", permissions=["change"])
    def confirm_appointments(self, request, queryset):
        n = queryset.update(status=Appointment.Status.ACCEPTED)
        self.message_user(request, f"{n} rendez-vous confirmé(s).")

    @admin.action(description="Annuler les rendez-vous sélectionnés", permissions=["change"])
    def cancel_appointments(self, request, queryset):
        n = queryset.update(status=Appointment.Status.REJECTED)
        self.message_user(request, f"{n} rendez-vous annulé(s).")
                  
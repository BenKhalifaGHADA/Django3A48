from django.shortcuts import render,get_object_or_404
from django.http import Http404
from AccountApp.models import Patient
from .models import Appointment
from django.views.generic import DetailView,CreateView
def MesRDV(request,patient_id):
    try:
       patient=Patient.objects.get(pk=patient_id)
    except Patient.DoesNotExist:
        raise Http404("Ce patient n'existe pas")
    appointments=Appointment.objects.filter(patient=patient).order_by('appointment_date')    
    return render(request,'AppointmentApp/mes_rdv.html',
                  {
                      'appointments': appointments,
                      'patient': patient,
                  })

# Create your views here.
def DetailRdv(request, patient_id, rdv_id):
    try:
        rdv = Appointment.objects.get(pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Ce rendez-vous n'existe pas pour ce patient.")
    return render(request, 'AppointmentApp/detail_rdv.html', {'rdv': rdv})


class DetailRdvView(DetailView):
    model=Appointment
    template_name="AppointmentApp/detail_rdv.html"
    context_object_name='rdv'

class PrendreRDV(CreateView):
    model=Appointment
    fields=['doctor','appointment_date','reason']
   

    def form_valid(self, form):
        form.instance.patient=get_object_or_404(Patient,pk=self.kwargs['patient_id'])
        return super().form_valid(form)
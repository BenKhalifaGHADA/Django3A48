from django.http import HttpResponse,Http404
from django.shortcuts import render
from django.views.generic import ListView
from .models import User, Doctor, Speciality,Patient

def bonjour(request,classe):
    return HttpResponse(f"Bonjour {classe} ")
# Create your views here.

def ListMedecin(request):
    doctors=Doctor.objects.all()
    context={'doctors':doctors}
    return render(request,'AccountApp/list_medecin.html',context)

def DetailMedecin(request,doctor_id):
    try:
        doctor=Doctor.objects.get(pk=doctor_id)
        context={
        'doctor':doctor,
        'appointments':doctor.appointments.all(),
        
        }
    except Doctor.DoesNotExist:
        raise Http404("Ce médecin n'existe pas")
    return render(request,'AccountApp/detail_medecin.html',context)

def ListPatient(request):
    patients=Patient.objects.all()
    return render(request,'Accountapp/list_patient.html',{'patients':patients})


class ListMedecinView(ListView):
    model=Doctor
    template_name="AccountApp/list_medecin.html"
    context_object_name='doctors'
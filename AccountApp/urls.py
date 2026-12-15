from django.urls import path

from . import views
urlpatterns = [
    path('bonjour/<str:classe>/',views.bonjour,name='bonjour'),
    path('medecins/',views.ListMedecin,name="listmedecin"),
    path('medecin/<str:doctor_id>/',views.DetailMedecin,
         name="detailmedecin"),
    path('patients/',views.ListPatient,name="ListPatient"),
    path('doctorsViews/',views.ListMedecinView.as_view(),name="doctorsViews")     
]

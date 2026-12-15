from django.urls import path

from . import views
urlpatterns = [
    path('<int:patient_id>/',views.MesRDV, name='mes_rdv'),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),
    path('<int:pk>/', views.DetailRdvView.as_view(), name='detail_rdv_genrique'),
    path('<int:patient_id>/nouveau/',views.PrendreRDV.as_view(),name="prendre_rdv"),
    
]
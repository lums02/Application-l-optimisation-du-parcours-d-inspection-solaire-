from django.urls import path
from . import views

urlpatterns = [
    path('', views.afficher_repertoire, name='repertoire'),       # route racine "/"
    path('repertoire/', views.afficher_repertoire, name='repertoire'),
    path('planification/', views.planification_mission, name='planification'),
    path('resultats/', views.planification_mission, name='resultats'),  # ou une vue dédiée
]

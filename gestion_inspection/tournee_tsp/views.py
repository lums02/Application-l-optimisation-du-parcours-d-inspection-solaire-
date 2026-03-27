from django.shortcuts import render
from .models import Ecole
from .algorithms.plus_proche_voisin import resoudre_tsp
import json

def planification_mission(request):
    """
    Gère la sélection des écoles et l'affichage de l'itinéraire optimisé.
    """
    # 1. Récupération du point de départ v0 (Bureau de l'inspection)
    try:
        bureau = Ecole.objects.get(est_bureau_inspection=True)
    except Ecole.DoesNotExist:
        return render(request, 'error.html', {'msg': "Point v0 non configuré."})

    # 2. Liste des écoles disponibles
    ecoles_disponibles = Ecole.objects.filter(est_bureau_inspection=False)

    if request.method == "POST":
        # 3. Récupération des IDs des écoles cochées
        ids_selectionnes = request.POST.getlist('ecoles')
        selection = Ecole.objects.filter(id__in=ids_selectionnes)

        if selection.exists():
            # 4. Appel du moteur d'optimisation
            itineraire, distance_totale = resoudre_tsp(bureau, selection)

            # 5. Calcul des performances
            temps_estime_min = round((distance_totale / 30) * 60)

            # 6. Transformer l'itinéraire en JSON pour le graphe
            itineraire_json = json.dumps([
                {"id": i+1, "nom": e.nom} for i, e in enumerate(itineraire)
            ])

            return render(request, 'resultats.html', {
                'itineraire': itineraire,
                'itineraire_json': itineraire_json,
                'distance': round(distance_totale, 2),
                'temps': temps_estime_min,
                'nb_ecoles': len(selection)
            })
        else:
            # ✅ Toujours retourner une réponse si aucune école n’est cochée
            return render(request, 'error.html', {'msg': "Aucune école sélectionnée."})

    # ✅ En GET, afficher la planification
    return render(request, 'planification.html', {
        'ecoles': ecoles_disponibles,
        'bureau': bureau
    })


def afficher_repertoire(request):
    """
    Interface de Gestion des Données (Le 'Répertoire').
    Affiche la liste des écoles enregistrées et le point v0.
    """
    ecoles = Ecole.objects.all().order_by('nom')
    return render(request, 'repertoire.html', {'ecoles': ecoles})

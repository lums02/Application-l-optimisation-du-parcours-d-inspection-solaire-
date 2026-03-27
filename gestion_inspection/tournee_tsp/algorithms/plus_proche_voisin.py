import math

# Fonction pour calculer la distance entre deux points (Latitude/Longitude) [4]
def calculer_distance(p1, p2):
    """
    Calcule la distance réelle en kilomètres entre deux écoles à partir de leurs coordonnées GPS.
    On utilise la formule de Haversine pour tenir compte de la sphéricité de la Terre.
    """
    R = 6371  # rayon de la Terre en km
    lat1, lon1 = math.radians(p1.latitude), math.radians(p1.longitude)
    lat2, lon2 = math.radians(p2.latitude), math.radians(p2.longitude)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))

    return R * c

# Implémentation de l'Heuristique du Plus Proche Voisin (Nearest Neighbor) [7], [8]
def resoudre_tsp(depart, ecoles_selectionnees):
    """
    depart : l'objet Ecole représentant le bureau de l'inspection (sommet v0).
    ecoles_selectionnees : liste des objets Ecole cochés par l'inspecteur.
    """
    # 1. Choisir la ville de départ et l'ajouter au chemin
    chemin = [depart] 
    non_visitees = list(ecoles_selectionnees)
    distance_totale = 0
    
    actuel = depart
    
    # 2. Tant qu'il reste des écoles non visitées
    while non_visitees:
        # 3. Chercher la ville la plus proche non visitée
        prochaine = min(non_visitees, key=lambda e: calculer_distance(actuel, e))
        
        # 4. Se déplacer : mettre à jour la distance totale et la position
        distance_totale += calculer_distance(actuel, prochaine)
        actuel = prochaine
        
        # 5. Ajouter au chemin et marquer comme visitée
        chemin.append(actuel)
        non_visitees.remove(actuel)
    
    # 6. Retour impératif au départ pour fermer le cycle hamiltonien
    distance_totale += calculer_distance(actuel, depart)
    chemin.append(depart)
    
    # Retourne l'itinéraire ordonné et le coût global (Z)
    return chemin, distance_totale

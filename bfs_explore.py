# bfs_explore.py
# -------------------------------------
# BFS sur l'espace des états du Pocket Cube
# pour explorer les distances depuis l'état résolu

from collections import deque
from pocket_cube import etat_resolu, appliquer_mouvement, generateurs

def bfs_exploration(profondeur_max=5):
    """
    Effectue un parcours BFS depuis l'état résolu jusqu'à une profondeur donnée.
    Retourne un dictionnaire état -> distance.
    """
    file = deque([etat_resolu])
    distances = {etat_resolu: 0}

    while file:
        etat = file.popleft()
        dist = distances[etat]

        # Stop si on a atteint la profondeur voulue
        if dist == profondeur_max:
            continue

        for m in generateurs.keys():
            nouvel_etat = appliquer_mouvement(etat, m)
            if nouvel_etat not in distances:
                distances[nouvel_etat] = dist + 1
                file.append(nouvel_etat)

    return distances


if __name__ == "__main__":
    print("Exploration BFS jusqu'à profondeur 5...")
    resultat = bfs_exploration(profondeur_max=5)
    print(f"Nombre d'états atteints : {len(resultat)}")

    # Afficher quelques distances
    exemples = list(resultat.items())[:10]
    for etat, d in exemples:
        print(f"État {etat} → distance = {d}")

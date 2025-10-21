# pocket_cube.py
# -------------------------------------
# Représentation simple du Pocket Cube (2x2)
# et définition des mouvements de base (U, R, F)

from collections import namedtuple

# Un état est représenté par une permutation des 8 coins (0..7)
# et leur orientation (0,1,2) pour chaque coin
Etat = namedtuple("Etat", ["coins", "orientations"])

# État résolu : coins en ordre, orientation = 0 partout
etat_resolu = Etat(tuple(range(8)), tuple([0]*8))

def appliquer_permutation(etat, permutation, orientation_change):
    """
    Applique une permutation et une modification d'orientation
    à un état donné et retourne le nouvel état.
    """
    # Nouvelle position des coins
    nouveaux_coins = tuple(etat.coins[i] for i in permutation)
    # Nouvelle orientation
    nouvelles_orientations = []
    for i, j in enumerate(permutation):
        nouvelle_orientation = (etat.orientations[j] + orientation_change[i]) % 3
        nouvelles_orientations.append(nouvelle_orientation)
    return Etat(nouveaux_coins, tuple(nouvelles_orientations))


# --- Définition des mouvements de base (U, R, F) ---
# Chaque mouvement est défini par une permutation des indices 0..7 et
# une modification des orientations correspondantes.

# Mouvement U (Up) : rotation de la face supérieure
perm_U = (3, 0, 1, 2, 4, 5, 6, 7)
orient_U = (0, 0, 0, 0, 0, 0, 0, 0)

# Mouvement R (Right)
perm_R = (0, 5, 2, 4, 3, 1, 6, 7)
orient_R = (0, 2, 0, 1, 1, 1, 0, 0)

# Mouvement F (Front)
perm_F = (1, 6, 2, 3, 0, 5, 4, 7)
orient_F = (1, 1, 0, 0, 2, 0, 2, 0)

# Dictionnaire des générateurs
generateurs = {
    "U": (perm_U, orient_U),
    "R": (perm_R, orient_R),
    "F": (perm_F, orient_F)
}

def appliquer_mouvement(etat, move_name):
    """Applique un mouvement nommé (U, R ou F) à l'état donné."""
    perm, orient = generateurs[move_name]
    return appliquer_permutation(etat, perm, orient)
# TP2_BioAlgo_2026.py
# Série TP N°2 - Algorithmique du texte
# Recherche de motifs exacts

# Importation des modules nécessaires
import time  # Pour mesurer les temps d'exécution (optionnel)
from collections import defaultdict  # Pour créer des dictionnaires avec des valeurs par défaut

print("=" * 80)
print("SÉRIE TP N°2 - RECHERCHE DE MOTIFS EXACTS")
print("=" * 80)

class RechercheMotifs:
    """
    Classe contenant tous les algorithmes de recherche de motifs
    Chaque méthode correspond à un algorithme spécifique
    """
    
    # EXERCICE 1a - Algorithme naïf
    @staticmethod  # Décorateur pour définir une méthode statique (pas besoin d'instance de classe)
    def recherche_naive(texte, motif):
        """
        Algorithme de recherche naïve
        Principe: comparer le motif à chaque position du texte
        
        Paramètres:
            texte: la chaîne de caractères dans laquelle chercher
            motif: la chaîne de caractères à rechercher
        
        Retourne:
            positions: liste des positions où le motif est trouvé
            comparaisons: nombre total de comparaisons effectuées
        """
        
        # n = longueur du texte, m = longueur du motif
        n, m = len(texte), len(motif)
        
        # Initialisation des listes/varialbes de retour
        positions = []  # Liste pour stocker les positions des occurrences
        comparaisons = 0  # Compteur de comparaisons
        
        print(f"\nRecherche naïve du motif '{motif}' dans le texte:")
        print(f"Texte: {texte}")
        print(f"Taille du texte: {n}, taille du motif: {m}")
        
        # Boucle principale: pour chaque position de début possible
        # On va de 0 à n-m car au-delà le motif ne tient pas dans le texte
        for i in range(n - m + 1):
            # On suppose qu'on a trouvé une correspondance
            match = True
            
            # Comparer caractère par caractère
            for j in range(m):
                comparaisons += 1  # Incrémenter le compteur à chaque comparaison
                if texte[i + j] != motif[j]:
                    # Si un caractère diffère, ce n'est pas une occurrence
                    match = False
                    break  # Sortir de la boucle interne
            
            # Si match est toujours True, on a trouvé une occurrence
            if match:
                positions.append(i)  # Ajouter la position à la liste
                print(f"  Occurrence trouvée à la position {i}")
        
        print(f"Nombre total de comparaisons: {comparaisons}")
        return positions, comparaisons
    
    # EXERCICE 1b - Algorithme de Morris et Pratt (MP)
    @staticmethod
    def calculer_bords(motif):
        """
        Calcule le tableau des bords (fonction préfixe) pour Morris-Pratt
        Cette fonction est le cœur de l'algorithme MP
        
        Principe: pour chaque position i dans le motif, on calcule la longueur
        du plus long bord (préfixe = suffixe) du préfixe motif[0..i]
        
        Paramètre:
            motif: la chaîne de caractères
        
        Retourne:
            bords: tableau des longueurs des bords pour chaque position
        """
        m = len(motif)  # Longueur du motif
        bords = [0] * m  # Initialisation du tableau avec des zéros
        k = 0  # k représente la longueur du bord courant
        
        # Parcourir le motif à partir de l'indice 1
        # (le bord à l'indice 0 est toujours 0)
        for i in range(1, m):
            # Tant qu'il y a un décalage et que les caractères ne correspondent pas
            while k > 0 and motif[k] != motif[i]:
                # Réduire k à la valeur du bord précédent
                k = bords[k-1]
            
            # Si les caractères correspondent
            if motif[k] == motif[i]:
                k += 1  # Allonger le bord
            
            # Stocker la longueur du bord pour la position i
            bords[i] = k
        
        return bords
    
    @staticmethod
    def recherche_mp(texte, motif):
        """
        Algorithme de Morris-Pratt (MP)
        Amélioration du naïf: utilise les bords pour éviter des comparaisons inutiles
        
        Paramètres:
            texte: la chaîne de caractères dans laquelle chercher
            motif: la chaîne de caractères à rechercher
        
        Retourne:
            positions: liste des positions où le motif est trouvé
            comparaisons: nombre total de comparaisons effectuées
        """
        n, m = len(texte), len(motif)
        positions = []  # Liste pour stocker les positions
        comparaisons = 0  # Compteur de comparaisons
        
        print(f"\nAlgorithme de Morris-Pratt - Motif: '{motif}'")
        print(f"Texte: {texte}")
        
        # Étape 1: calculer le tableau des bords
        bords = RechercheMotifs.calculer_bords(motif)
        print(f"Tableau des bords: {bords}")
        
        j = 0  # j est l'indice dans le motif
        # Parcourir le texte caractère par caractère (i est l'indice dans le texte)
        for i in range(n):
            # Incrémenter le compteur de comparaisons
            comparaisons += 1
            print(f"\n  Étape {i}: Texte[{i}]='{texte[i]}', Motif[{j}]='{motif[j]}'")
            
            # Tant qu'il y a un décalage et que les caractères diffèrent
            while j > 0 and texte[i] != motif[j]:
                print(f"    Échec, décalage: j={j} -> bords[{j-1}]={bords[j-1]}")
                # Réduire j à la valeur du bord (reculer dans le motif)
                j = bords[j-1]
                comparaisons += 1  # Compter la comparaison du while
            
            # Si les caractères correspondent
            if texte[i] == motif[j]:
                print(f"    Correspondance, j avance: {j} -> {j+1}")
                j += 1  # Avancer dans le motif
            
            # Si j a atteint la fin du motif, on a trouvé une occurrence
            if j == m:
                position = i - m + 1  # Calculer la position de début
                positions.append(position)
                print(f"  >>> Motif trouvé à la position {position}")
                # Préparer pour la recherche suivante
                j = bords[j-1]
        
        print(f"\nNombre total de comparaisons: {comparaisons}")
        return positions, comparaisons
    
    # EXERCICE 1c - Algorithme de Boyer-Moore (BM)
    @staticmethod
    def calculer_dictionnaire_bm(motif):
        """
        Calcule le dictionnaire des décalages pour Boyer-Moore
        (règle du mauvais caractère)
        
        Principe: pour chaque caractère du motif (sauf le dernier),
        on stocke la distance de sa position à la fin du motif
        
        Paramètre:
            motif: la chaîne de caractères
        
        Retourne:
            dico: dictionnaire {caractère: décalage}
        """
        m = len(motif)
        dico = {}
        
        # Parcourir le motif (sauf le dernier caractère)
        # La règle: si le caractère est trouvé, on décale pour aligner
        # la dernière occurrence de ce caractère avec la position courante
        for i in range(m - 1):
            dico[motif[i]] = m - 1 - i  # Distance jusqu'à la fin
        
        return dico
    
    @staticmethod
    def recherche_bm(texte, motif):
        """
        Algorithme de Boyer-Moore (BM)
        Recherche de droite à gauche avec des décalages intelligents
        
        Paramètres:
            texte: la chaîne de caractères dans laquelle chercher
            motif: la chaîne de caractères à rechercher
        
        Retourne:
            positions: liste des positions où le motif est trouvé
            comparaisons: nombre total de comparaisons effectuées
        """
        n, m = len(texte), len(motif)
        positions = []
        comparaisons = 0
        
        print(f"\nAlgorithme de Boyer-Moore - Motif: '{motif}'")
        print(f"Texte: {texte}")
        
        # Étape 1: calculer le dictionnaire des décalages
        dico = RechercheMotifs.calculer_dictionnaire_bm(motif)
        print(f"Tableau dictionnaire: {dico}")
        
        i = 0  # i est la position de début de la fenêtre dans le texte
        
        # Tant que la fenêtre peut être placée
        while i <= n - m:
            # Afficher la fenêtre courante
            print(f"\n  Fenêtre à la position {i}: {texte[i:i+m]}")
            
            j = m - 1  # j est l'indice dans le motif (on commence par la fin)
            
            # Comparer de droite à gauche
            while j >= 0:
                comparaisons += 1
                if texte[i + j] == motif[j]:
                    print(f"    Comparaison: texte[{i+j}]='{texte[i+j]}' == motif[{j}]='{motif[j]}' ✓")
                    j -= 1  # Continuer vers la gauche
                else:
                    # Mésappariement trouvé
                    print(f"    Comparaison: texte[{i+j}]='{texte[i+j]}' != motif[{j}]='{motif[j]}' ✗")
                    
                    # Calculer le décalage selon la règle du mauvais caractère
                    # Si le caractère est dans le dictionnaire, prendre cette valeur
                    # Sinon, décaler de m (longueur du motif)
                    decalage = dico.get(texte[i + j], m)
                    print(f"    Décalage: {decalage} positions")
                    i += decalage  # Décaler la fenêtre
                    break  # Sortir de la boucle interne
            
            # Si j < 0, on a comparé tout le motif sans échec
            if j < 0:  # Motif trouvé
                positions.append(i)
                print(f"  >>> Motif trouvé à la position {i}")
                i += 1  # Décaler d'1 pour chercher d'autres occurrences
        
        print(f"\nNombre total de comparaisons: {comparaisons}")
        return positions, comparaisons
    
    # EXERCICE 3 - Toutes les occurrences avec Boyer-Moore
    @staticmethod
    def recherche_bm_toutes_occ(texte, motif):
        """
        Version modifiée de Boyer-Moore qui retourne toutes les occurrences
        (simplifiée pour la clarté)
        
        Paramètres:
            texte: la chaîne de caractères dans laquelle chercher
            motif: la chaîne de caractères à rechercher
        
        Retourne:
            positions: liste des positions où le motif est trouvé
            comparaisons: nombre total de comparaisons effectuées
        """
        n, m = len(texte), len(motif)
        positions = []
        comparaisons = 0
        
        # Calculer le dictionnaire des décalages
        dico = RechercheMotifs.calculer_dictionnaire_bm(motif)
        
        i = 0  # Position de la fenêtre
        while i <= n - m:
            j = m - 1  # Commencer par la fin du motif
            
            # Comparer de droite à gauche
            while j >= 0 and texte[i + j] == motif[j]:
                comparaisons += 1
                j -= 1
            
            if j < 0:  # Motif trouvé
                positions.append(i)
                i += 1  # Décaler d'1 pour la prochaine recherche
            else:
                comparaisons += 1  # Compter la comparaison qui a échoué
                # Décaler selon la règle du mauvais caractère
                decalage = dico.get(texte[i + j], m)
                i += max(1, decalage)  # Au moins 1 de décalage
        
        return positions, comparaisons
    
    # EXERCICE 2 - Rabin-Karp pour plusieurs motifs
    @staticmethod
    def fonction_hachage(chaine, base, q):
        """
        Calcule la valeur de hachage d'une chaîne
        Utilise la formule: h = (h * base + ord(caractère)) mod q
        
        Paramètres:
            chaine: la chaîne à hacher
            base: la base pour le calcul (10 ou 111 dans l'énoncé)
            q: le modulo pour le hachage
        
        Retourne:
            h: la valeur de hachage
        """
        h = 0
        # Parcourir chaque caractère de la chaîne
        for char in chaine:
            # Mettre à jour le hachage: (ancien * base + code ASCII) mod q
            h = (h * base + ord(char)) % q
        return h
    
    @staticmethod
    def recherche_rabin_karp(texte, motifs, base, q):
        """
        Algorithme de Rabin-Karp pour rechercher plusieurs motifs simultanément
        Utilise le hachage pour comparer rapidement les fenêtres
        
        Paramètres:
            texte: la chaîne de caractères dans laquelle chercher
            motifs: liste des motifs à rechercher (même longueur)
            base: la base pour le calcul de hachage
            q: le modulo pour le hachage
        
        Retourne:
            positions: liste des (position, motif) trouvés
            comparaisons: nombre de comparaisons directes
            collisions: nombre de faux positifs (collisions de hachage)
        """
        n = len(texte)  # Longueur du texte
        m = len(motifs[0])  # Longueur des motifs (tous identiques)
        
        # Vérifier que tous les motifs ont la même longueur
        for motif in motifs:
            if len(motif) != m:
                raise ValueError("Tous les motifs doivent avoir la même longueur")
        
        print(f"\nAlgorithme de Rabin-Karp (base={base}, q={q})")
        print(f"Texte: {texte}")
        print(f"Motifs: {motifs}")
        
        # Étape 1: calculer les hachages de tous les motifs
        hachages_motifs = {}  # Dictionnaire {hachage: [liste des motifs]}
        for motif in motifs:
            # Calculer le hachage du motif
            h = RechercheMotifs.fonction_hachage(motif, base, q)
            
            # Ajouter le motif à la liste correspondant à ce hachage
            if h not in hachages_motifs:
                hachages_motifs[h] = []  # Créer une liste si elle n'existe pas
            hachages_motifs[h].append(motif)
        
        print(f"Tableau de correspondance (hachage -> motifs):")
        for h, motif_list in hachages_motifs.items():
            print(f"  {h}: {motif_list}")
        
        # Étape 2: pré-calculer la puissance de base^(m-1) mod q
        # Cette valeur est utilisée pour le calcul glissant du hachage
        puissance = pow(base, m-1, q)
        
        # Étape 3: calculer le hachage de la première fenêtre du texte
        h_window = RechercheMotifs.fonction_hachage(texte[:m], base, q)
        
        # Initialiser les résultats
        positions = []  # Liste des (position, motif) trouvés
        comparaisons = 0  # Nombre de comparaisons directes
        collisions = 0  # Nombre de collisions (faux positifs)
        
        print(f"\nParcours du texte:")
        # Parcourir toutes les positions possibles
        for i in range(n - m + 1):
            print(f"\n  Fenêtre [{i}:{i+m}] = '{texte[i:i+m]}', hachage={h_window}")
            
            # Étape 4: vérifier si le hachage correspond à un motif
            if h_window in hachages_motifs:
                print(f"    Hachage correspond à: {hachages_motifs[h_window]}")
                
                # Vérifier chaque motif ayant ce hachage
                for motif in hachages_motifs[h_window]:
                    comparaisons += 1  # Compter la comparaison directe
                    
                    # Comparaison directe pour confirmer (éviter les faux positifs)
                    if texte[i:i+m] == motif:
                        positions.append((i, motif))
                        print(f"    >>> Motif '{motif}' trouvé à la position {i}")
                    else:
                        # C'est une collision (faux positif)
                        collisions += 1
                        print(f"    Collision avec '{motif}' (faux positif)")
            
            # Étape 5: calculer le hachage de la prochaine fenêtre (méthode glissante)
            if i < n - m:
                # Formule de hachage glissant:
                # h_new = ( (h_old - premier_caractère * puissance) * base + nouveau_caractère ) mod q
                h_window = ( (h_window - ord(texte[i]) * puissance) * base + ord(texte[i+m]) ) % q
        
        print(f"\nRésultats:")
        print(f"  - Nombre de comparaisons: {comparaisons}")
        print(f"  - Nombre de collisions: {collisions}")
        print(f"  - Positions trouvées: {positions}")
        
        return positions, comparaisons, collisions

# Partie principale du script - Tests des algorithmes
if __name__ == "__main__":
    # Créer un alias pour la classe (raccourci)
    rm = RechercheMotifs
    
    print("\n" + "=" * 60)
    print("EXERCICE 1 - COMPARAISON DES ALGORITHMES")
    print("=" * 60)
    
    # Définir les données de test
    texte = "GCATCGCAGAGAGTATACAGTACG"
    motif = "GCAGAGAG"
    
    print(f"Texte: {texte}")
    print(f"Motif: {motif}")
    
    # Tester les trois algorithmes
    print("\n--- TEST DE L'ALGORITHME NAÏF ---")
    _, comp_naive = rm.recherche_naive(texte, motif)
    
    print("\n--- TEST DE L'ALGORITHME MORRIS-PRATT ---")
    _, comp_mp = rm.recherche_mp(texte, motif)
    
    print("\n--- TEST DE L'ALGORITHME BOYER-MOORE ---")
    _, comp_bm = rm.recherche_bm(texte, motif)
    
    # Afficher le tableau comparatif
    print("\n" + "=" * 60)
    print("TABLEAU COMPARATIF DES ALGORITHMES")
    print("-" * 60)
    print(f"{'Algorithme':<20} {'Nombre de comparaisons'}")
    print("-" * 60)
    print(f"{'Naïf':<20} {comp_naive}")
    print(f"{'Morris-Pratt':<20} {comp_mp}")
    print(f"{'Boyer-Moore':<20} {comp_bm}")
    
    # Analyse des résultats
    print("\nANALYSE:")
    if comp_bm < comp_mp and comp_bm < comp_naive:
        print("✓ Boyer-Moore est le plus efficace pour cet exemple")
    elif comp_mp < comp_naive:
        print("✓ Morris-Pratt est plus efficace que le naïf")
    
    print("\n" + "=" * 60)
    print("EXERCICE 2 - RABIN-KARP (RECHERCHE DE MOTIFS MULTIPLES)")
    print("=" * 60)
    
    # Données de test pour Rabin-Karp
    texte_rk = "ABRACADABRA"
    motifs = ["ABRA", "CADA", "DABR", "BRAC"]
    
    print(f"Texte: {texte_rk}")
    print(f"Motifs: {motifs}")
    
    # Test avec base=10, q=29 (premier paramètre)
    print("\n--- CONFIGURATION 1: base=10, q=29 ---")
    rm.recherche_rabin_karp(texte_rk, motifs, base=10, q=29)
    
    # Test avec base=111, q=41 (deuxième paramètre)
    print("\n--- CONFIGURATION 2: base=111, q=41 ---")
    rm.recherche_rabin_karp(texte_rk, motifs, base=111, q=41)
    
    print("\n" + "=" * 60)
    print("EXERCICE 3 - BOYER-MOORE (TOUTES LES OCCURRENCES)")
    print("=" * 60)
    
    # Données de test pour toutes les occurrences
    texte_bm = "GATCGATCGAATCGATC"
    motif_bm = "GATC"
    
    print(f"Texte: {texte_bm}")
    print(f"Motif: {motif_bm}")
    
    # Tester la recherche de toutes les occurrences
    positions, comp = rm.recherche_bm_toutes_occ(texte_bm, motif_bm)
    print(f"Positions trouvées: {positions}")
    print(f"Nombre de comparaisons: {comp}")
    
    # Vérification
    print("\nVérification manuelle:")
    for pos in positions:
        print(f"  Position {pos}: {texte_bm[pos:pos+len(motif_bm)]}")
# TP1_BioAlgo_2026.py
# Série TP N°1 - Algorithmique du texte
# Plus long facteur commun et plus longue sous-séquence commune

import time
import itertools

print("=" * 80)
print("SÉRIE TP N°1 - ALGORITHMIQUE DU TEXTE")
print("=" * 80)

class AlgorithmesTexte:
    
    # EXERCICE 1 - Facteurs
    @staticmethod
    def TabFact(S, L):
        """Retourne tous les facteurs de longueur L d'une chaîne S"""
        facteurs = []
        n = len(S)
        if L > n or L < 1:
            return facteurs
        for i in range(n - L + 1):
            facteurs.append(S[i:i+L])
        return facteurs
    
    @staticmethod
    def tousLesFacteurs(S):
        """Retourne tous les facteurs de toutes les longueurs"""
        facteurs_par_longueur = {}
        n = len(S)
        for L in range(n, 0, -1):
            facteurs_par_longueur[L] = AlgorithmesTexte.TabFact(S, L)
        return facteurs_par_longueur
    
    # EXERCICE 2 - Plus long facteur commun (version naïve)
    @staticmethod
    def PlusLongFactC_naive(S1, S2):
        """Plus long facteur commun entre deux chaînes - version naïve"""
        print(f"\nS1 = {S1}")
        print(f"S2 = {S2}")
        print("-" * 40)
        
        # Afficher tous les facteurs
        facteurs_S1 = AlgorithmesTexte.tousLesFacteurs(S1)
        facteurs_S2 = AlgorithmesTexte.tousLesFacteurs(S2)
        
        print("Facteurs de S1:")
        n1 = len(S1)
        total_facteurs1 = 0
        for L in range(n1, 0, -1):
            fact_list = facteurs_S1[L]
            print(f"  Longueur {L}: {fact_list}")
            total_facteurs1 += len(fact_list)
        print(f"Nombre total de facteurs de S1: {total_facteurs1}")
        
        print("\nFacteurs de S2:")
        n2 = len(S2)
        total_facteurs2 = 0
        for L in range(n2, 0, -1):
            fact_list = facteurs_S2[L]
            print(f"  Longueur {L}: {fact_list}")
            total_facteurs2 += len(fact_list)
        print(f"Nombre total de facteurs de S2: {total_facteurs2}")
        
        # Recherche du plus long facteur commun
        max_len = min(n1, n2)
        facteurs_communs = []
        
        for L in range(max_len, 0, -1):
            facteurs_communs_L = []
            for fact in facteurs_S1[L]:
                if fact in facteurs_S2[L]:
                    facteurs_communs_L.append(fact)
            if facteurs_communs_L:
                facteurs_communs = facteurs_communs_L
                break
        
        if facteurs_communs:
            print(f"\nPlus long(s) facteur(s) commun(s): {facteurs_communs}")
        else:
            print("\nAucun facteur commun trouvé")
        
        return facteurs_communs
    
    # EXERCICE 5 - Table des suffixes
    @staticmethod
    def TabSuff(S):
        """Construit la table des suffixes d'une chaîne S"""
        n = len(S)
        suffixes = []
        
        # Générer tous les suffixes
        for i in range(n):
            suffixes.append(S[i:])
        
        print(f"\nS = {S}")
        print("-" * 40)
        
        # a) Dans l'ordre décroissant des longueurs
        print("\nSuffixes dans l'ordre décroissant des longueurs:")
        for i in range(n):
            print(f"  {suffixes[i]}")
        
        # b) Dans l'ordre alphabétique croissant
        suffixes_triees = sorted(suffixes)
        print("\nSuffixes dans l'ordre alphabétique croissant:")
        for suffixe in suffixes_triees:
            print(f"  {suffixe}")
        
        return suffixes
    
    # EXERCICE 6 - Plus long facteur commun avec table des suffixes
    @staticmethod
    def PlusLongFactC_suffixes(S1, S2):
        """Plus long facteur commun utilisant la table des suffixes"""
        print(f"\nS1 = {S1}")
        print(f"S2 = {S2}")
        print("-" * 40)
        
        # Afficher les suffixes
        print("\nSuffixes de S1:")
        suffixes_S1 = AlgorithmesTexte.TabSuff(S1)
        
        print("\nSuffixes de S2:")
        suffixes_S2 = AlgorithmesTexte.TabSuff(S2)
        
        # Construire tous les facteurs à partir des préfixes des suffixes
        facteurs_communs = set()
        
        for suff1 in suffixes_S1:
            for suff2 in suffixes_S2:
                # Trouver le plus long préfixe commun entre suff1 et suff2
                min_len = min(len(suff1), len(suff2))
                for l in range(min_len, 0, -1):
                    if suff1[:l] == suff2[:l]:
                        facteurs_communs.add(suff1[:l])
                        break
        
        # Trouver la longueur maximale
        if facteurs_communs:
            max_len = max(len(f) for f in facteurs_communs)
            plus_long_facteurs = [f for f in facteurs_communs if len(f) == max_len]
            print(f"\nPlus long(s) facteur(s) commun(s): {plus_long_facteurs}")
            return plus_long_facteurs
        else:
            print("\nAucun facteur commun trouvé")
            return []
    
    # EXERCICE 7 - Plus long facteur commun par programmation dynamique (matrice)
    @staticmethod
    def PlusLongFactC_dynamique(S1, S2):
        """Plus long facteur commun par programmation dynamique"""
        n1, n2 = len(S1), len(S2)
        
        # Créer la matrice
        matrice = [[0] * (n2 + 1) for _ in range(n1 + 1)]
        
        # Variables pour suivre le max
        max_len = 0
        fin_pos_S1 = 0
        
        # Remplir la matrice
        for i in range(1, n1 + 1):
            for j in range(1, n2 + 1):
                if S1[i-1] == S2[j-1]:
                    matrice[i][j] = matrice[i-1][j-1] + 1
                    if matrice[i][j] > max_len:
                        max_len = matrice[i][j]
                        fin_pos_S1 = i
                else:
                    matrice[i][j] = 0
        
        # Afficher la matrice
        print("\nMatrice de programmation dynamique:")
        print("    " + " ".join(list(S2)))
        for i in range(1, n1 + 1):
            ligne = [str(matrice[i][j]) for j in range(1, n2 + 1)]
            print(f"{S1[i-1]}  " + " ".join(ligne))
        
        # Récupérer le plus long facteur commun
        if max_len > 0:
            facteur = S1[fin_pos_S1 - max_len:fin_pos_S1]
            print(f"\nPlus long facteur commun: '{facteur}' (longueur: {max_len})")
            return facteur
        else:
            print("\nAucun facteur commun trouvé")
            return ""
    
    # EXERCICE 2 (sous-séquences) - sousSeq
    @staticmethod
    def sousSeq(W, S):
        """Vérifie si W est une sous-séquence de S"""
        print(f"\nVérifier si '{W}' est sous-séquence de '{S}'")
        
        i = 0  # index dans W
        j = 0  # index dans S
        
        while i < len(W) and j < len(S):
            if W[i] == S[j]:
                i += 1
            j += 1
        
        est_sous_sequence = (i == len(W))
        if est_sous_sequence:
            print(f"  ✓ '{W}' est une sous-séquence de '{S}'")
        else:
            print(f"  ✗ '{W}' n'est pas une sous-séquence de '{S}'")
        
        return est_sous_sequence
    
    # EXERCICE 2 (sous-séquences) - PLSouseqC (plus longue sous-séquence commune)
    @staticmethod
    def PLSouseqC(S1, S2):
        """Plus longue sous-séquence commune par programmation dynamique"""
        n1, n2 = len(S1), len(S2)
        
        # Créer la matrice
        matrice = [[0] * (n2 + 1) for _ in range(n1 + 1)]
        
        # Remplir la matrice
        for i in range(1, n1 + 1):
            for j in range(1, n2 + 1):
                if S1[i-1] == S2[j-1]:
                    matrice[i][j] = matrice[i-1][j-1] + 1
                else:
                    matrice[i][j] = max(matrice[i-1][j], matrice[i][j-1])
        
        # Afficher la matrice
        print(f"\nS1 = {S1}")
        print(f"S2 = {S2}")
        print("\nMatrice de programmation dynamique (LCS):")
        print("    " + " ".join(list(S2)))
        for i in range(1, n1 + 1):
            ligne = [str(matrice[i][j]) for j in range(1, n2 + 1)]
            print(f"{S1[i-1]}  " + " ".join(ligne))
        
        # Reconstruire la plus longue sous-séquence commune
        pls = []
        i, j = n1, n2
        while i > 0 and j > 0:
            if S1[i-1] == S2[j-1]:
                pls.append(S1[i-1])
                i -= 1
                j -= 1
            elif matrice[i-1][j] > matrice[i][j-1]:
                i -= 1
            else:
                j -= 1
        
        pls.reverse()
        pls_str = ''.join(pls)
        
        print(f"\nPlus longue sous-séquence commune: '{pls_str}' (longueur: {len(pls_str)})")
        return pls_str
    
    # Fonction de test de performance
    @staticmethod
    def comparer_performances(S1, S2):
        """Compare les performances des 3 méthodes"""
        print("\n" + "=" * 60)
        print(f"COMPARAISON DES PERFORMANCES")
        print(f"S1 (longueur {len(S1)}): {S1}")
        print(f"S2 (longueur {len(S2)}): {S2}")
        print("=" * 60)
        
        # Méthode naïve (avec tableau des facteurs)
        start = time.time()
        resultat_naif = AlgorithmesTexte.PlusLongFactC_naive(S1, S2)
        temps_naif = time.time() - start
        
        # Méthode avec suffixes
        start = time.time()
        resultat_suffixes = AlgorithmesTexte.PlusLongFactC_suffixes(S1, S2)
        temps_suffixes = time.time() - start
        
        # Méthode dynamique
        start = time.time()
        resultat_dyn = AlgorithmesTexte.PlusLongFactC_dynamique(S1, S2)
        temps_dyn = time.time() - start
        
        # Tableau comparatif
        print("\n" + "=" * 60)
        print("TABLEAU COMPARATIF DES TEMPS D'EXÉCUTION")
        print("-" * 60)
        print(f"{'Méthode':<20} {'Temps (s)':<15} {'Résultat'}")
        print("-" * 60)
        print(f"{'Naïve':<20} {temps_naif:<15.6f} {resultat_naif}")
        print(f"{'Suffixes':<20} {temps_suffixes:<15.6f} {resultat_suffixes}")
        print(f"{'Dynamique':<20} {temps_dyn:<15.6f} {resultat_dyn}")
        print("-" * 60)
        
        # Analyse
        print("\nANALYSE:")
        if temps_naif > temps_dyn and temps_suffixes > temps_dyn:
            print("✓ La méthode dynamique est la plus rapide")
        elif temps_naif < temps_dyn and temps_naif < temps_suffixes:
            print("✓ La méthode naïve est la plus rapide (surprise!)")
        else:
            print("✓ La méthode des suffixes est la plus rapide")
        
        print("\nComplexités théoriques:")
        print("  - Méthode naïve: O(n² * m) où n est la longueur des chaînes")
        print("  - Méthode suffixes: O(n³) dans le pire cas")
        print("  - Méthode dynamique: O(n²)")

# Tests
if __name__ == "__main__":
    algo = AlgorithmesTexte
    
    # Exercice 1-2-3: Test avec l'exemple donné
    print("\n" + "=" * 60)
    print("EXERCICES 1-2-3: TEST AVEC L'EXEMPLE DONNÉ")
    print("=" * 60)
    S1 = "CAATGCATTCGAAT"
    S2 = "AGATTCTATGCGATCC"
    algo.PlusLongFactC_naive(S1, S2)
    
    # Exercice 5: Table des suffixes
    print("\n" + "=" * 60)
    print("EXERCICE 5: TABLE DES SUFFIXES")
    print("=" * 60)
    algo.TabSuff("BANANA")
    
    # Exercice 6: Plus long facteur commun avec suffixes
    print("\n" + "=" * 60)
    print("EXERCICE 6: PLUS LONG FACTEUR COMMUN AVEC SUFFIXES")
    print("=" * 60)
    algo.PlusLongFactC_suffixes(S1, S2)
    
    # Exercice 7: Plus long facteur commun par programmation dynamique
    print("\n" + "=" * 60)
    print("EXERCICE 7: PLUS LONG FACTEUR COMMUN (PROG. DYNAMIQUE)")
    print("=" * 60)
    algo.PlusLongFactC_dynamique(S1, S2)
    
    # Exercice 2 (sous-séquences) - sousSeq
    print("\n" + "=" * 60)
    print("EXERCICE 2 (sous-séquences) - VÉRIFICATION SOUS-SÉQUENCE")
    print("=" * 60)
    algo.sousSeq("ATG", "CAATGCATTCGAAT")
    algo.sousSeq("XYZ", "CAATGCATTCGAAT")
    
    # Exercice 2 (sous-séquences) - Plus longue sous-séquence commune
    print("\n" + "=" * 60)
    print("EXERCICE 2 - PLUS LONGUE SOUS-SÉQUENCE COMMUNE")
    print("=" * 60)
    S1_seq = "CAATCGGCTT"
    S2_seq = "AGATGGATC"
    algo.PLSouseqC(S1_seq, S2_seq)
    
    # Tests de performance avec différentes longueurs
    print("\n" + "=" * 60)
    print("TESTS DE PERFORMANCE")
    print("=" * 60)
    
    tests = [
        ("ABC", "DEF"),
        ("ABCD", "ACED"),
        ("CAATGCAT", "AGATTCTA"),
        ("CAATGCATTCGAAT", "AGATTCTATGCGATCC"),
    ]
    
    for s1, s2 in tests:
        algo.comparer_performances(s1, s2)
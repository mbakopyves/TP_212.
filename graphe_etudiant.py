UE = ["UE1", "UE2", "UE3", "UE4", "UE5", "UE6"]

noms_UE = {
    "UE1": "Mathématiques",
    "UE2": "Informatique",
    "UE3": "Physique",
    "UE4": "Anglais",
    "UE5": "Algorithmes",
    "UE6": "Bases de données"
}

inscriptions = {
    "Alice" : ["UE1", "UE2", "UE3"],
    "Bob"   : ["UE2", "UE4", "UE5"],
    "Carol" : ["UE1", "UE3", "UE6"],
    "David" : ["UE4", "UE5", "UE6"],
    "Eve"   : ["UE2", "UE3", "UE5"]
}


def charger_donnees():
    print("Liste des UE :")
    for code in UE:
        print(code, ":", noms_UE[code])

    print("\nInscriptions :")
    for etudiant, ues in inscriptions.items():
        print(etudiant, ":", ues)

    return UE, inscriptions


def detecter_conflits(UE, inscriptions):
    conflits = set()
    for etudiant, ues in inscriptions.items():
        for i in range(len(ues)):
            for j in range(i + 1, len(ues)):
                paire = tuple(sorted([ues[i], ues[j]]))
                conflits.add(paire)
    return conflits


def construire_matrice(UE, conflits):
    n = len(UE)
    matrice = [[0] * n for _ in range(n)]
    for (ue1, ue2) in conflits:
        i = UE.index(ue1)
        j = UE.index(ue2)
        matrice[i][j] = 1
        matrice[j][i] = 1
    return matrice


def afficher_matrice(UE, matrice):
    print("\nMatrice d'adjacence :")
    print("      ", end="")
    for ue in UE:
        print(f"  {ue}", end="")
    print()
    for i in range(len(UE)):
        print(f"  {UE[i]} |", end="")
        for j in range(len(UE)):
            print(f"   {matrice[i][j]}", end="")
        print()


def construire_liste_adjacence(UE, conflits):
    liste_adj = {ue: [] for ue in UE}
    for (ue1, ue2) in conflits:
        liste_adj[ue1].append(ue2)
        liste_adj[ue2].append(ue1)
    for ue in liste_adj:
        liste_adj[ue].sort()
    return liste_adj


def afficher_liste_adjacence(liste_adj):
    print("\nListe d'adjacence :")
    for ue, voisins in liste_adj.items():
        print(f"  {ue} -> {voisins}")


def calculer_degres(UE, matrice):
    degres = {}
    for i in range(len(UE)):
        degres[UE[i]] = sum(matrice[i])
    return degres


def afficher_degres(degres):
    print("\nDegrés des sommets :")
    for ue, degre in degres.items():
        print(f"  {ue} : {degre}")
    print("Degré max :", max(degres.values()))
    print("Degré min :", min(degres.values()))


if __name__ == "__main__":
    UE, inscriptions = charger_donnees()

    conflits = detecter_conflits(UE, inscriptions)
    print("\nConflits détectés :")
    for c in sorted(conflits):
        print(" ", c[0], "<->", c[1])

    matrice = construire_matrice(UE, conflits)
    afficher_matrice(UE, matrice)

    liste_adj = construire_liste_adjacence(UE, conflits)
    afficher_liste_adjacence(liste_adj)

    degres = calculer_degres(UE, matrice)
    afficher_degres(degres)





# graph/graph.py
# Équipe A — Construction du graphe de conflits
# Projet : Planification d'examens par coloration de graphes

# 
# CLASSE GRAPH
# 

class Graph:
    """
    Représente le graphe de conflits entre les UE.
    Chaque sommet = une UE
    Chaque arête  = deux UE partagent au moins un étudiant
    """

    def __init__(self):
        # Dictionnaire : { "INF201": ["INF202", "INF203"], ... }
        self.adjacence = {}
        
        # Liste des sommets dans l'ordre d'insertion
        self.vertices = []


    # 
    # AJOUT DE SOMMETS ET D'ARETES
    # 

    def add_vertex(self, vertex):
        """Ajoute un sommet (UE) au graphe."""
        if vertex not in self.adjacence:
            self.adjacence[vertex] = []
            self.vertices.append(vertex)

    def add_edge(self, vertex1, vertex2):
        """Ajoute une arête entre deux UE en conflit."""
        # S'assurer que les deux sommets existent
        self.add_vertex(vertex1)
        self.add_vertex(vertex2)

        # Ajouter dans les deux sens (graphe non orienté)
        if vertex2 not in self.adjacence[vertex1]:
            self.adjacence[vertex1].append(vertex2)
        if vertex1 not in self.adjacence[vertex2]:
            self.adjacence[vertex2].append(vertex1)


    # LISTE D'ADJACENCE

    def get_vertices(self):
        """Retourne la liste de tous les sommets."""
        return self.vertices

    def get_neighbors(self, vertex):
        """Retourne les voisins d'un sommet."""
        return self.adjacence.get(vertex, [])

    def get_degree(self, vertex):
        """Retourne le degré d'un sommet."""
        return len(self.adjacence.get(vertex, []))

    def afficher_liste_adjacence(self):
        """Affiche la liste d'adjacence dans le terminal."""
        print("\nListe d'adjacence :")
        for ue in self.vertices:
            voisins = self.get_neighbors(ue)
            print(f"  {ue} → {voisins}")


    # MATRICE D'ADJACENCE

    def get_matrice_adjacence(self):
        """Construit et retourne la matrice d'adjacence."""
        n = len(self.vertices)

        # Créer une matrice NxN remplie de 0
        matrice = [[0] * n for _ in range(n)]

        # Remplir la matrice
        for i, ue1 in enumerate(self.vertices):
            for j, ue2 in enumerate(self.vertices):
                if ue2 in self.adjacence[ue1]:
                    matrice[i][j] = 1

        return matrice

    def afficher_matrice(self):
        """Affiche la matrice d'adjacence dans le terminal."""
        matrice = self.get_matrice_adjacence()

        print("\nMatrice d'adjacence :\n")

        # En-tête
        print(f"{'':>10}", end="")
        for ue in self.vertices:
            print(f"{ue:>10}", end="")
        print()

        # Lignes
        for i, ue in enumerate(self.vertices):
            print(f"{ue:>10}", end="")
            for val in matrice[i]:
                print(f"{val:>10}", end="")
            print()


    # STATISTIQUES

    def number_of_vertices(self):
        """Retourne le nombre de sommets."""
        return len(self.vertices)

    def number_of_edges(self):
        """Retourne le nombre d'arêtes."""
        total = sum(len(voisins) for voisins in self.adjacence.values())
        return total // 2

    def afficher_statistiques(self):
        """Affiche les statistiques du graphe."""
        print("\nStatistiques du graphe :")
        print(f"  Nombre de sommets : {self.number_of_vertices()}")
        print(f"  Nombre d'arêtes   : {self.number_of_edges()}")
        print("\n  Degré de chaque sommet :")
        for ue in self.vertices:
            print(f"    {ue} → degré {self.get_degree(ue)}")


# PROGRAMME PRINCIPAL — TESTS

if __name__ == "__main__":

    # Créer le graphe
    g = Graph()

    # Ajouter les UE
    g.add_vertex("INF201")
    g.add_vertex("INF202")
    g.add_vertex("INF203")
    g.add_vertex("INF204")

    # Ajouter les conflits (arêtes)
    g.add_edge("INF201", "INF202")
    g.add_edge("INF201", "INF203")
    g.add_edge("INF202", "INF204")
    g.add_edge("INF203", "INF204")

    # Afficher les résultats
    g.afficher_liste_adjacence()
    g.afficher_matrice()
    g.afficher_statistiques()
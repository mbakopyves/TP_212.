# Handover Phase 1 — Construction du Graphe

## Fichiers produits
- graph/graph.py

## Méthodes disponibles

| Méthode | Description |

| add_vertex(vertex) | Ajoute une UE 

| add_edge(v1, v2) | Ajoute un conflit entre deux UE 

| get_vertices() | Retourne la liste des UE 

| get_neighbors(vertex) | Retourne les voisins d'une UE 

| get_degree(vertex) | Retourne le degré d'une UE 

| number_of_vertices() | Retourne le nombre de sommets 

| number_of_edges() | Retourne le nombre d'arêtes 

| get_matrice_adjacence() | Retourne la matrice d'adjacence 


## Comment utiliser le graphe

```python
from graph.graph import Graph

# Créer le graphe
g = Graph()

# Ajouter des UE
g.add_vertex("INF201")
g.add_vertex("INF202")

# Ajouter un conflit
g.add_edge("INF201", "INF202")

# Utiliser
g.get_neighbors("INF201")   # → ["INF202"]
g.number_of_vertices()      # → 2
g.number_of_edges()         # → 1
```

## Problèmes connus
- Les données sont fictives pour le moment
- Le chargement CSV n'est pas encore implémenté

## Recommandations pour l'équipe suivante
- Utiliser get_vertices() pour récupérer la liste des UE
- Utiliser get_neighbors() pour accéder aux voisins
- Le graphe est non orienté — chaque arête est dans les deux sens




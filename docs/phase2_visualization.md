# Phase 2 — Visualisation du Graphe

## Équipe concernée

Équipe B

Durée estimée : 1 jour

---

# Objectif

L'objectif de cette phase est de représenter visuellement le graphe construit lors de la Phase 1.

Cette visualisation permettra :

- de vérifier que le graphe a été correctement construit ;
- d'identifier visuellement les conflits entre UE ;
- de fournir des illustrations pour le rapport final ;
- de préparer le terrain pour les algorithmes de coloration.

---

# Contexte

L'équipe A a développé le module :

```text
graph/graph.py
```

Ce module contient la classe :

```python
Graph
```

et expose les méthodes suivantes :

```python
add_vertex(vertex)
add_edge(vertex1, vertex2)

get_vertices()
get_neighbors(vertex)

get_degree(vertex)

number_of_vertices()
number_of_edges()

get_matrice_adjacence()
```

La structure du graphe ne doit pas être modifiée.

---

# Livrable attendu

Fichier principal :

```text
visualization/graph_view.py
```

---

# Technologies autorisées

Python

Bibliothèques :

```python
networkx
matplotlib
```

---

# Fonctionnalités obligatoires

## Création du graphe NetworkX

Le programme doit être capable de convertir la structure Graph existante en graphe NetworkX.

Exemple :

```python
nx.Graph()
```

---

## Affichage du graphe

Le programme doit afficher :

- les sommets ;
- les arêtes ;
- les labels des UE.

---

## Génération d'image

Le programme doit sauvegarder automatiquement :

```text
graph.png
```

dans un dossier :

```text
output/
```

---

# Résultat attendu

Exemple :

```text
INF201 -------- INF202
   |
   |
INF203
```

Le résultat réel devra être généré sous forme graphique.

---

# Vérifications obligatoires

Le programme doit permettre de vérifier :

- le nombre de sommets affichés ;
- le nombre d'arêtes affichées ;
- la cohérence visuelle du graphe.

---

# Ce qu'il ne faut PAS faire

Ne pas modifier :

```text
graph/graph.py
```

sauf bug bloquant validé par le chef de projet.

---

Ne pas implémenter :

- Welsh-Powell
- DSATUR
- Affectation des salles
- Export CSV

Ces fonctionnalités appartiennent aux phases suivantes.

---

# Utilisation des IA

Avant toute génération de code avec une IA :

fournir les documents :

```text
docs/architecture.md
docs/phase2_visualization.md
docs/handover/handover_phase1.md
```

comme contexte.

L'IA doit respecter l'architecture du projet.

---

# Tests à réaliser

Créer un graphe de test.

Vérifier :

- affichage correct des sommets ;
- affichage correct des arêtes ;
- génération du fichier PNG ;
- absence d'erreurs.

---

# Critères de validation

La phase sera considérée comme terminée si :

✓ le graphe est affiché correctement

✓ les labels sont visibles

✓ le PNG est généré

✓ le code est documenté

✓ les tests sont concluants

✓ le document de transmission est rédigé

---

# Transmission à l'équipe suivante

À la fin de cette phase :

Créer :

```text
docs/handover/handover_phase2.md
```

Ce document devra contenir :

## Travail réalisé

## Fichiers modifiés

## Dépendances ajoutées

## Méthodes créées

## Exemple d'utilisation

## Problèmes connus

## Recommandations pour l'équipe C

L'équipe C utilisera ensuite le graphe validé pour implémenter l'algorithme de coloration Welsh-Powell.

---

# Objectif final de la phase

Produire :

```text
visualization/graph_view.py

output/graph.png

docs/handover/handover_phase2.md
```

sans modifier l'architecture générale du projet.

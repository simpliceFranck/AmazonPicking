# AmazonPicking – Optimisation de parcours de picking

## 🎯 Objectif du projet

Ce projet simule un **problème de picking en entrepôt** :
déterminer **l’ordre optimal de collecte d’articles** afin de **minimiser la distance totale parcourue** par un opérateur ou un robot.

Le projet met l’accent sur :

* la **modélisation algorithmique**
* la **comparaison de stratégies**
* la **testabilité et la robustesse du code**

---

## 🧠 Approche algorithmique

Le problème est assimilable à une variante du **Traveling Salesman Problem (TSP)**, connu pour sa complexité combinatoire.

### Stratégies mises en œuvre

* **A*** : calcul des distances réelles entre deux points dans une grille
* **Cache de distances** : évite les recalculs coûteux
* **Élagage (Branch & Bound)** : abandonne les chemins sous-optimaux
* **Heuristique gloutonne (nearest-first)** : fournit une borne supérieure réaliste

👉 Cette combinaison permet de trouver une **solution optimale** tout en maîtrisant la complexité.

---

## 🧪 Qualité et tests

* **Tests unitaires et d’intégration**
* **Cas limites couverts** (absence de chemin, élagage)
* Couverture de code élevée sur le cœur algorithmique

```bash
pytest --cov=. --cov-report term-missing
```

---

## 📁 Structure du projet

```
AmazonPicking/
├── astar.py            # Pathfinding
├── optimizer.py        # Optimisation de l'ordre de picking
├── distance_cache.py   # Cache des distances
├── grid.py             # Modélisation de l'entrepôt
├── order.py            # Modèle de commande
└── tests/              # Tests unitaires et d'intégration
```

---

## 🚀 Exécution

```bash
python -m AmazonPicking.main
```

---

## 🔍 Pourquoi cette approche ?

* Une solution naïve devient rapidement inutilisable
* L’heuristique gloutonne fournit une bonne approximation initiale
* L’élagage réduit drastiquement l’espace de recherche
* Le code reste **lisible, testable et maintenable**

---

## 📌 Pistes d’amélioration

* Benchmark comparatif avec une approche naïve
* Visualisation du parcours
* Extension à des entrepôts de grande taille
* Contraintes temporelles ou multi-robots
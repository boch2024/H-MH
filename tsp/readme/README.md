# Problème du voyageur de commerce (TSP)

Trouver le circuit le plus court qui passe une seule fois par chacune des 10 villes et revient à la ville de départ.

## Représentation

Une solution est une permutation des villes, par exemple `[3, 0, 5, 1, ...]`.
La qualité d'une solution est la longueur totale du circuit (distance euclidienne). Plus elle est petite, meilleure est la solution.

## Contenu

| Fichier | Algorithme |
|---|---|
| `tabou_recuit.py` | Recherche tabou et recuit simulé |
| `algo_gen.py` | Algorithme génétique |
| `pso.py` | Optimisation par essaim de particules (PSO) |
| `aco.py` | Colonie de fourmis (ACO) |

## Principe de chaque méthode

- **Tabou** : on explore les voisins (échange de deux villes) et on garde en mémoire les derniers mouvements interdits pour éviter de tourner en rond.
- **Recuit simulé** : on accepte parfois une moins bonne solution, avec une probabilité qui diminue quand la température baisse.
- **Algorithme génétique** : sélection par tournoi, croisement d'ordre, mutation par échange, élitisme.
- **PSO** : chaque particule est un vecteur de réels, décodé en permutation par tri.
- **ACO** : les fourmis construisent des circuits selon les phéromones et l'inverse de la distance. Les phéromones s'évaporent puis sont renforcées sur les bons circuits.

## Exécution

```
python tabou_recuit.py
python algo_gen.py
python pso.py
python aco.py
```

Les algorithmes sont aléatoires, donc le résultat peut varier légèrement d'une exécution à l'autre.

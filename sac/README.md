# Problème du sac à dos (0/1)

Choisir parmi 10 objets ceux à mettre dans le sac pour maximiser la valeur totale, sans dépasser la capacité de 70.

## Données

| Objet | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Valeur | 60 | 100 | 120 | 80 | 30 | 50 | 70 | 40 | 90 | 20 |
| Poids | 10 | 20 | 30 | 15 | 5 | 12 | 18 | 8 | 25 | 4 |

Capacité : 70

## Représentation

Une solution est une liste de 0 et de 1, par exemple `[1, 0, 1, 0, ...]` (1 = objet pris).
La qualité d'une solution est sa valeur totale, et elle vaut 0 si le poids dépasse la capacité.

## Contenu

| Fichier | Algorithme |
|---|---|
| `tabou_recuit.py` | Recherche tabou et recuit simulé |
| `algo_gen.py` | Algorithme génétique |
| `pso.py` | PSO binaire |
| `aco.py` | Colonie de fourmis (ACO) |

## Principe de chaque méthode

- **Tabou** : voisinage par inversion d'un bit, avec une liste tabou des derniers mouvements.
- **Recuit simulé** : acceptation probabiliste des solutions moins bonnes selon la température.
- **Algorithme génétique** : sélection par tournoi, croisement à un point, mutation de bits, élitisme.
- **PSO binaire** : la vitesse est convertie en probabilité (sigmoïde) de mettre un bit à 1.
- **ACO** : les fourmis ajoutent des objets selon les phéromones et le rapport valeur/poids.

## Résultat attendu

La valeur optimale pour cette instance est **360** (objets 0, 1, 3, 4, 5, 7, pour un poids de 70).

## Exécution

```
python tabou_recuit.py
python algo_gen.py
python pso.py
python aco.py
```

Les algorithmes sont aléatoires, donc le résultat peut varier légèrement d'une exécution à l'autre.

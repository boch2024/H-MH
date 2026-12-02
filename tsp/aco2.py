import random
import numpy as np

distance_matrix = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
    [2, 10, 0, 1, 4, 3, 3, 4, 2, 3],
    [7, 4, 1, 0, 2, 15, 7, 7, 5, 4],
    [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
    [2, 3, 3, 7, 7, 0, 1, 7, 2, 10],
    [5, 7, 3, 7, 3, 1, 0, 2, 1, float('inf')],
    [7, 7, 4, 7, 2, 7, 2, 0, 1, 10],
    [6, 8, 2, 5, 2, 2, 1, 1, 0, 15],
    [5, 2, 3, 4, 7, 10, float('inf'), 10, 15, 0]
]

NB_VILLES = len(distance_matrix)
pheromone_matrix = np.full((NB_VILLES, NB_VILLES), 0.1)

num_ants = 20
taux_evaporation = 0.5
depot_pheromones = 1.0
alpha = 1.0
beta = 2.0
nb_iterations_aco = 100


def calculer_distance_totale(chemin):
    distance = 0
    for i in range(len(chemin) - 1):
        distance += distance_matrix[chemin[i]][chemin[i + 1]]
    distance += distance_matrix[chemin[-1]][chemin[0]]
    return distance


def calculer_probabilites(ville_actuelle, visite):
    valeurs_pheromones = pheromone_matrix[ville_actuelle]
    attraits = []

    for ville in range(NB_VILLES):
        if ville not in visite:
            distance = distance_matrix[ville_actuelle][ville]
            pheromone = valeurs_pheromones[ville]
            attrait = (pheromone ** alpha) * ((1 / distance) ** beta)
            attraits.append((ville, attrait))

    total = sum(a for _, a in attraits)

    if total == 0:
        return [(ville, 1 / len(attraits)) for ville, _ in attraits]

    return [(ville, a / total) for ville, a in attraits]


def choisir_prochaine_ville(probabilites):
    rand = random.random()
    prob_cumulative = 0

    for ville, prob in probabilites:
        prob_cumulative += prob
        if rand <= prob_cumulative:
            return ville

    return probabilites[-1][0]


def tour_de_fourmi():
    ville_depart = random.randint(0, NB_VILLES - 1)
    visite = {ville_depart}
    chemin = [ville_depart]

    while len(visite) < NB_VILLES:
        ville_actuelle = chemin[-1]
        probabilites = calculer_probabilites(ville_actuelle, visite)
        prochaine_ville = choisir_prochaine_ville(probabilites)
        visite.add(prochaine_ville)
        chemin.append(prochaine_ville)

    return chemin


def mettre_a_jour_pheromones(chemins):
    global pheromone_matrix

    pheromone_matrix *= (1 - taux_evaporation)

    for chemin in chemins:
        distance = calculer_distance_totale(chemin)

        if distance == float('inf'):
            continue

        depot = depot_pheromones / distance
        for i in range(len(chemin) - 1):
            pheromone_matrix[chemin[i]][chemin[i + 1]] += depot
        pheromone_matrix[chemin[-1]][chemin[0]] += depot


def colonie_de_fourmis(nb_fourmis, nb_iterations):
    meilleur_chemin = None
    meilleure_distance = float('inf')

    for _ in range(nb_iterations):
        chemins_fourmis = [tour_de_fourmi() for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(chemins_fourmis)

        meilleur_actuel = min(chemins_fourmis, key=calculer_distance_totale)
        distance_actuelle = calculer_distance_totale(meilleur_actuel)

        if distance_actuelle < meilleure_distance:
            meilleur_chemin = meilleur_actuel
            meilleure_distance = distance_actuelle

    return meilleur_chemin


if __name__ == "__main__":
    chemin_final = colonie_de_fourmis(num_ants, nb_iterations_aco)

    print("Meilleur Chemin:", chemin_final)
    print("Distance Totale:", calculer_distance_totale(chemin_final))

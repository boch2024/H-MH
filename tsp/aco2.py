import math
import random
import numpy as np
from matplotlib import pyplot as plt
from neo4j import GraphDatabase

INF = float("inf")

matrice_distances = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
    [2, 10, 0, 1, 4, 3, 3, 4, 2, 3],
    [7, 4, 1, 0, 2, 15, 7, 7, 5, 4],
    [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
    [2, 3, 3, 7, 7, 0, 1, 7, 2, 10],
    [5, 7, 3, 7, 3, 1, 0, 2, 1, INF],
    [7, 7, 4, 7, 2, 7, 2, 0, 1, 10],
    [6, 8, 2, 5, 2, 2, 1, 1, 0, 15],
    [5, 2, 3, 4, 7, 10, INF, 10, 15, 0]
]

NB_VILLES = len(matrice_distances)


def calculate_distance(solution, matrice_distances):
    distance_totale = 0
    n = len(solution)

    for i in range(n):
        u = solution[i]
        v = solution[(i + 1) % n]

        if matrice_distances[u][v] == INF:
            return INF

        distance_totale += matrice_distances[u][v]

    return distance_totale


def calculer_probabilites(ville_actuelle, visite, pheromones, matrice_distances, alpha, beta):
    attraits = []

    for ville in range(len(matrice_distances)):
        if ville not in visite:
            distance = matrice_distances[ville_actuelle][ville]
            attrait = (pheromones[ville_actuelle][ville] ** alpha) * ((1 / distance) ** beta)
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


def tour_de_fourmi(pheromones, matrice_distances, alpha, beta):
    n = len(matrice_distances)
    ville_depart = random.randint(0, n - 1)
    visite = {ville_depart}
    chemin = [ville_depart]

    while len(visite) < n:
        probabilites = calculer_probabilites(
            chemin[-1], visite, pheromones, matrice_distances, alpha, beta
        )
        prochaine_ville = choisir_prochaine_ville(probabilites)
        visite.add(prochaine_ville)
        chemin.append(prochaine_ville)

    return chemin


def mettre_a_jour_pheromones(pheromones, chemins, matrice_distances, taux_evaporation, depot_pheromones):
    pheromones *= (1 - taux_evaporation)

    for chemin in chemins:
        distance = calculate_distance(chemin, matrice_distances)

        if distance == INF:
            continue

        depot = depot_pheromones / distance
        for i in range(len(chemin)):
            pheromones[chemin[i]][chemin[(i + 1) % len(chemin)]] += depot


def colonie_de_fourmis(
    matrice_distances,
    nb_fourmis=20,
    nb_iterations=100,
    taux_evaporation=0.5,
    depot_pheromones=1.0,
    alpha=1.0,
    beta=2.0
):
    n = len(matrice_distances)
    pheromones = np.full((n, n), 0.1)
    meilleur_chemin = None
    meilleure_distance = INF

    for _ in range(nb_iterations):
        chemins = [
            tour_de_fourmi(pheromones, matrice_distances, alpha, beta)
            for _ in range(nb_fourmis)
        ]
        mettre_a_jour_pheromones(
            pheromones, chemins, matrice_distances, taux_evaporation, depot_pheromones
        )

        meilleur_actuel = min(chemins, key=lambda c: calculate_distance(c, matrice_distances))
        distance_actuelle = calculate_distance(meilleur_actuel, matrice_distances)

        if distance_actuelle < meilleure_distance:
            meilleur_chemin = meilleur_actuel.copy()
            meilleure_distance = distance_actuelle

    return meilleur_chemin, meilleure_distance


def tracer_chemin_tsp(solution, distance, matrice_distances):
    fig, ax = plt.subplots(figsize=(8, 8))
    n = len(matrice_distances)

    angles = [2 * math.pi * i / n for i in range(n)]
    positions = [(math.cos(a), math.sin(a)) for a in angles]

    for ville, (x, y) in enumerate(positions):
        ax.scatter(x, y, color="black", s=70, zorder=3)
        ax.text(
            x * 1.15, y * 1.15, f"Ville {ville + 1}",
            ha="center", va="center", fontsize=9
        )

    circuit = solution + [solution[0]]

    for i in range(len(circuit) - 1):
        u, v = circuit[i], circuit[i + 1]
        x1, y1 = positions[u]
        x2, y2 = positions[v]

        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(arrowstyle="->", color="seagreen", linewidth=2)
        )

        ax.text(
            (x1 + x2) / 2, (y1 + y2) / 2,
            str(matrice_distances[u][v]),
            fontsize=8, color="darkgreen", ha="center", va="center",
            bbox=dict(facecolor="white", edgecolor="none", pad=1)
        )

    ax.set_title(f"Colonie de Fourmis (ACO)\nDistance totale : {distance:.2f}")
    ax.set_aspect("equal")
    ax.axis("off")
    plt.tight_layout()
    plt.show()


def ingestion_neo4j(tx, solution, matrice_distances):
    tx.run("MATCH (n) DETACH DELETE n")
    for i in range(len(solution)):
        cur_index = solution[i]
        next_index = solution[(i + 1) % len(solution)]
        ville = f"ville_{cur_index + 1}"
        next_ville = f"ville_{next_index + 1}"
        distance = matrice_distances[cur_index][next_index]
        tx.run(
            "MERGE (v1:Ville {nom: $ville}) "
            "MERGE (v2:Ville {nom: $next_ville}) "
            "MERGE (v1)-[:CHEMIN {distance: $distance}]->(v2)",
            ville=ville,
            next_ville=next_ville,
            distance=distance)


def sauvegarder_dans_neo4j(solution, matrice_distances):
    driver = GraphDatabase.driver("neo4j://127.0.0.1:7687", auth=("neo4j", "bech1234"))
    with driver.session() as session:
        session.execute_write(ingestion_neo4j, solution, matrice_distances)
    driver.close()


if __name__ == "__main__":
    random.seed(42)

    sol_aco, dist_aco = colonie_de_fourmis(
        matrice_distances,
        nb_fourmis=20,
        nb_iterations=100,
        taux_evaporation=0.5,
        depot_pheromones=1.0,
        alpha=1.0,
        beta=2.0
    )

    print("=" * 55)
    print("COLONIE DE FOURMIS (ACO) - TSP")
    print("=" * 55)
    print("Meilleure solution :", [v + 1 for v in sol_aco] + [sol_aco[0] + 1])
    print(f"Distance minimale : {dist_aco:.2f}")

    sauvegarder_dans_neo4j(sol_aco, matrice_distances)

    tracer_chemin_tsp(sol_aco, dist_aco, matrice_distances)

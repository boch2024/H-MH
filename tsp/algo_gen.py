import random
import math

villes = [(60, 200), (180, 200), (80, 180), (140, 180), (20, 160),
          (100, 160), (200, 160), (140, 140), (40, 120), (100, 120)]
n = len(villes)

def distance(a, b):
    return math.hypot(villes[a][0] - villes[b][0], villes[a][1] - villes[b][1])

def longueur(tour):
    return sum(distance(tour[i], tour[(i + 1) % n]) for i in range(n))

def selection(pop):
    return min(random.sample(pop, 3), key=longueur)

def croisement(p1, p2):
    a, b = sorted(random.sample(range(n), 2))
    enfant = [None] * n
    enfant[a:b + 1] = p1[a:b + 1]
    reste = [v for v in p2 if v not in enfant[a:b + 1]]
    k = 0
    for i in range(n):
        if enfant[i] is None:
            enfant[i] = reste[k]
            k += 1
    return enfant

def mutation(tour, taux=0.1):
    tour = tour[:]
    if random.random() < taux:
        i, j = random.sample(range(n), 2)
        tour[i], tour[j] = tour[j], tour[i]
    return tour

def algo_genetique(taille_pop=50, generations=200):
    pop = []
    for _ in range(taille_pop):
        t = list(range(n))
        random.shuffle(t)
        pop.append(t)
    for _ in range(generations):
        pop.sort(key=longueur)
        nouvelle = pop[:2]
        while len(nouvelle) < taille_pop:
            enfant = croisement(selection(pop), selection(pop))
            nouvelle.append(mutation(enfant))
        pop = nouvelle
    return min(pop, key=longueur)

if __name__ == "__main__":
    tour = algo_genetique()
    print("Tour     :", tour)
    print("Longueur :", round(longueur(tour), 2))

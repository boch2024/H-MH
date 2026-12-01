import random
import math

valeurs = [60, 100, 120, 80, 30, 50, 70, 40, 90, 20]
poids = [10, 20, 30, 15, 5, 12, 18, 8, 25, 4]
capacite = 70
n = len(valeurs)

def fitness(sol):
    p = sum(poids[i] for i in range(n) if sol[i])
    v = sum(valeurs[i] for i in range(n) if sol[i])
    return v if p <= capacite else 0

def tabou(iterations=200, taille_tabou=5):
    courante = [random.randint(0, 1) for _ in range(n)]
    meilleure = courante[:]
    liste_tabou = []
    for _ in range(iterations):
        voisins = []
        for i in range(n):
            v = courante[:]
            v[i] = 1 - v[i]
            voisins.append((fitness(v), i, v))
        voisins.sort(reverse=True)
        for f, i, v in voisins:
            if i not in liste_tabou or f > fitness(meilleure):
                courante = v
                liste_tabou.append(i)
                if len(liste_tabou) > taille_tabou:
                    liste_tabou.pop(0)
                break
        if fitness(courante) > fitness(meilleure):
            meilleure = courante[:]
    return meilleure

def recuit_simule(T0=100, Tmin=0.01, alpha=0.95, iter_par_palier=50):
    courante = [random.randint(0, 1) for _ in range(n)]
    meilleure = courante[:]
    T = T0
    while T > Tmin:
        for _ in range(iter_par_palier):
            voisin = courante[:]
            i = random.randrange(n)
            voisin[i] = 1 - voisin[i]
            delta = fitness(voisin) - fitness(courante)
            if delta > 0 or random.random() < math.exp(delta / T):
                courante = voisin
                if fitness(courante) > fitness(meilleure):
                    meilleure = courante[:]
        T *= alpha
    return meilleure

def afficher(nom, sol):
    print(nom)
    print("Solution :", sol)
    print("Valeur   :", fitness(sol))
    print("Poids    :", sum(poids[i] for i in range(n) if sol[i]))
    print()

if __name__ == "__main__":
    afficher("Recherche tabou", tabou())
    afficher("Recuit simule", recuit_simule())

import random
import math

villes = [(60, 200), (180, 200), (80, 180), (140, 180), (20, 160),
          (100, 160), (200, 160), (140, 140), (40, 120), (100, 120)]
n = len(villes)

def distance(a, b):
    return math.hypot(villes[a][0] - villes[b][0], villes[a][1] - villes[b][1])

def longueur(tour):
    return sum(distance(tour[i], tour[(i + 1) % n]) for i in range(n))

def decoder(pos):
    return sorted(range(n), key=lambda i: pos[i])

def pso(nb_particules=50, iterations=200, w=0.7, c1=1.5, c2=1.5):
    pos = [[random.random() for _ in range(n)] for _ in range(nb_particules)]
    vit = [[random.uniform(-0.1, 0.1) for _ in range(n)] for _ in range(nb_particules)]
    pbest = [p[:] for p in pos]
    gbest = min(pos, key=lambda p: longueur(decoder(p)))[:]

    for _ in range(iterations):
        for k in range(nb_particules):
            for d in range(n):
                r1, r2 = random.random(), random.random()
                vit[k][d] = (w * vit[k][d]
                             + c1 * r1 * (pbest[k][d] - pos[k][d])
                             + c2 * r2 * (gbest[d] - pos[k][d]))
                pos[k][d] += vit[k][d]
            if longueur(decoder(pos[k])) < longueur(decoder(pbest[k])):
                pbest[k] = pos[k][:]
                if longueur(decoder(pbest[k])) < longueur(decoder(gbest)):
                    gbest = pbest[k][:]
    return decoder(gbest)

if __name__ == "__main__":
    tour = pso()
    print("Tour     :", tour)
    print("Longueur :", round(longueur(tour), 2))

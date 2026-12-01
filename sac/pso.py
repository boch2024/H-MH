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

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def pso(nb_particules=30, iterations=100, w=0.7, c1=1.5, c2=1.5):
    pos = [[random.randint(0, 1) for _ in range(n)] for _ in range(nb_particules)]
    vit = [[random.uniform(-1, 1) for _ in range(n)] for _ in range(nb_particules)]
    pbest = [p[:] for p in pos]
    gbest = max(pos, key=fitness)[:]

    for _ in range(iterations):
        for k in range(nb_particules):
            for d in range(n):
                r1, r2 = random.random(), random.random()
                vit[k][d] = (w * vit[k][d]
                             + c1 * r1 * (pbest[k][d] - pos[k][d])
                             + c2 * r2 * (gbest[d] - pos[k][d]))
                pos[k][d] = 1 if random.random() < sigmoid(vit[k][d]) else 0
            if fitness(pos[k]) > fitness(pbest[k]):
                pbest[k] = pos[k][:]
                if fitness(pbest[k]) > fitness(gbest):
                    gbest = pbest[k][:]
    return gbest

if __name__ == "__main__":
    sol = pso()
    print("Solution :", sol)
    print("Valeur   :", fitness(sol))
    print("Poids    :", sum(poids[i] for i in range(n) if sol[i]))

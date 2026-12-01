import random

valeurs = [60, 100, 120, 80, 30, 50, 70, 40, 90, 20]
poids = [10, 20, 30, 15, 5, 12, 18, 8, 25, 4]
capacite = 70
n = len(valeurs)

def fitness(sol):
    p = sum(poids[i] for i in range(n) if sol[i])
    v = sum(valeurs[i] for i in range(n) if sol[i])
    return v if p <= capacite else 0

def selection(pop):
    return max(random.sample(pop, 3), key=fitness)

def croisement(p1, p2):
    point = random.randint(1, n - 1)
    return p1[:point] + p2[point:], p2[:point] + p1[point:]

def mutation(sol, taux=0.05):
    return [1 - g if random.random() < taux else g for g in sol]

def algo_genetique(taille_pop=30, generations=100):
    pop = [[random.randint(0, 1) for _ in range(n)] for _ in range(taille_pop)]
    for _ in range(generations):
        pop.sort(key=fitness, reverse=True)
        nouvelle = pop[:2]
        while len(nouvelle) < taille_pop:
            e1, e2 = croisement(selection(pop), selection(pop))
            nouvelle.append(mutation(e1))
            nouvelle.append(mutation(e2))
        pop = nouvelle[:taille_pop]
    return max(pop, key=fitness)

if __name__ == "__main__":
    sol = algo_genetique()
    print("Solution :", sol)
    print("Valeur   :", fitness(sol))
    print("Poids    :", sum(poids[i] for i in range(n) if sol[i]))

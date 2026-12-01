import random

valeurs = [60, 100, 120, 80, 30, 50, 70, 40, 90, 20]
poids = [10, 20, 30, 15, 5, 12, 18, 8, 25, 4]
capacite = 70
n = len(valeurs)

def fitness(sol):
    p = sum(poids[i] for i in range(n) if sol[i])
    v = sum(valeurs[i] for i in range(n) if sol[i])
    return v if p <= capacite else 0

def aco(nb_fourmis=20, iterations=100, alpha=1, beta=2, rho=0.1):
    tau = [1.0] * n
    eta = [valeurs[i] / poids[i] for i in range(n)]
    meilleure, meilleur_f = None, -1

    def construire():
        sol = [0] * n
        reste = capacite
        candidats = [i for i in range(n) if poids[i] <= reste]
        while candidats:
            probas = [(tau[i] ** alpha) * (eta[i] ** beta) for i in candidats]
            i = random.choices(candidats, weights=probas)[0]
            sol[i] = 1
            reste -= poids[i]
            candidats = [j for j in candidats if sol[j] == 0 and poids[j] <= reste]
        return sol

    for _ in range(iterations):
        solutions = [construire() for _ in range(nb_fourmis)]
        tau = [(1 - rho) * t for t in tau]
        for sol in solutions:
            f = fitness(sol)
            for i in range(n):
                if sol[i]:
                    tau[i] += f / 1000
            if f > meilleur_f:
                meilleure, meilleur_f = sol[:], f
    return meilleure

if __name__ == "__main__":
    sol = aco()
    print("Solution :", sol)
    print("Valeur   :", fitness(sol))
    print("Poids    :", sum(poids[i] for i in range(n) if sol[i]))

# 1. On définit d'abord la fonction
def fact(x):
    res = 1
    for i in range(2, x + 1):  # x + 1 pour inclure x
        res = res * i
    return res

# 2. On demande la saisie utilisateur
x = int(input("donner un entier pour calculer son factorielle = "))

# 3. Boucle de vérification (entre 5 et 15)
while not (5 <= x <= 15):
    x = int(input("donner un entier pour calculer son factorielle = "))

# 4. On calcule et on affiche le résultat avec print()
print("La factorielle est :", fact(x))

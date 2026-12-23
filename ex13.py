chaine = input("Entrez une chaine : ")

resultat=""
for c in chaine:
    if c not in resultat:
        resultat=resultat+c
print(resultat)
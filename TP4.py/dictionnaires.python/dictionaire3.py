constantes={"temperature":37.2,
            "frequence_cardiaque":78,
           "frequence_respiratoire":16,
            "saturation_oxygene":98 }
#afficher toutes les constantes
print(constantes)
#afficher la temperature
print(constantes["temperature"])
#modifier le fréquence cardiaque à 82
constantes["frequence_cardiaque"]=82
#ajouter une nouvelle constante
constantes["pression_arterielle"]=56
#afficher toutes les clés et leurs valeurs
for cle,valeur in constantes.items() :
    print(cle,":",valeur)
#calculer la moyenne des valeurs numériques
M=sum(constantes.values())/len(constantes.values())
print(M)
#Créer une liste contenant uniquement les noms des constantes
l=constantes.keys()
print(l)
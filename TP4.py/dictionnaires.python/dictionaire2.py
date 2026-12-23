equipements = {"ECG001":"Fonctionnel","IRM001":"En maintenance",
              "SCN001":"Fonctionnel","ECH001":"Hors service"}
#afficher tous les équipements
print(equipements)
#afficher l'état de l'équipement "IRM001"
print(equipements["IRM001"])
#ajouter un nouvel équipement
equipements["DEF001"]="Fonctionnel"
#modifier l'état
equipements["ECH001"]="En maintenance"
#supprimer l'équipement "SCN001"
del equipements["SCN001"]
#afficher uniquement les équpements fonctionels
for code,etat in equipements.items():
    if etat=="fonctionel":
         print(code,":",etat)
#compter le nombre totale d'équipements
print(len(equipements))
#compter le nombre totale d'équipements fonctionels
i=0
for etat in equipements.values():
     if etat=="Fonctionnel":
          i+=1
print("Nombre d'équipements Fonctionnels : ",i)
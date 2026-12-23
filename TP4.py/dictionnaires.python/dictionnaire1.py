patient={"ID":"P001","nom":"Ahmed","âge":25,
         "taille":1.75,"poid":70.5,"groupe_sanguin":"0+"}
print(patient)
print(patient["nom"])
print(patient["âge"])
print(patient["groupe_sanguin"])
patient["poid"]=72.0
patient["sexe"]="M"
del patient ["taille"]
print(patient.keys())
print(patient.values())
for cle,valeur in patient .items():
    print(cle,":",valeur)
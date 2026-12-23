patients = {    "P001": {        "nom": "Ahmed",        "age": 25,        "temperature": 37.1    }, 
             "P002" :{"nom": "Sara",        "age": 30,        "temperature": 36.8    },   
             "P003": { "nom": "Youssef",        "age": 40,        "temperature": 37.5    }} 

#afficher les informations de tous les patients
print(patients)
#afficher le nom du patient"P002"
print(patients["P002"]["nom"])
#afficher la temperature du patient"P003"
print(patients["P003"]["temperature"])
#ajouter un quetrieme patient
patients["P004"]={"nom":"omar","age":34,"temperature":37.0}
#modifier l'age du patient"P001"
patients["P001"]["age"]=26
#calculer la temperature moyenne des patients
somme_temp=0
for infos in patients.values():
    somme_temp+=infos["temperature"]
moyenne_temp=somme_temp/len(patients)
print("Temperature moyenne :",moyenne_temp)
#afficher les patients avec une temperature>37.0
for id_patient,infos in patients.items():
    if infos["temperature"]>37.0:
        print(id_patient,":",infos["nom"],"-",infos["temperature"])
#afficher le nbr totale de patients
print("Nombre total de patients : ",len(patients))
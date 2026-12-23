r=["ECG001","Patient A",78,"Normal"]
identifiant,patient,frequence,etat=r
print(identifiant)
print(patient)
print(frequence)
print(etat)
identifiant,etat=etat,identifiant
print(identifiant)
print(etat)
nouvelle_tuple=[identifiant,frequence,etat]
print(nouvelle_tuple)

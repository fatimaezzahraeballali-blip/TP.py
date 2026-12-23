rapport = """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal""" 
#afficher le raport complet.
print(rapport)
#compter le nombre de caractères.
print(len(rapport))
#compter le nombre de fois où le mot "ECG" apparaît. 
print(rapport.count("ECG"))
# Vérifier si le rapport contient le mot "Normal". 
print("Normal" in rapport)
# Remplacer "Normal" par "À vérifier" dans une nouvelle chaîne.
nouveau_rapport=rapport.replace("Normal","À vérifier")
# Séparer le rapport en lignes avec splitlines(). 
print(rapport.splitlines())
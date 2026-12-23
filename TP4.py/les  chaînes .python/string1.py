identifiant = " p001-2026 "
print(identifiant)
#supprimer les espaces au  début et à la fin. 
identifiant=identifiant.strip()
#convertir la  chaîne en majuscules.
identifiant=identifiant.upper()
#remplacer le tiret par un underscore_.
identifiant=identifiant.replace("-","_")
#vèrifier si la  chaîne commence par "P001".
print(identifiant.startswith("P001"))
#vèrifier si la  chaîne comtient "2026".
print("2026" in identifiant)
#afficher le rèsultat finale.
print(identifiant)
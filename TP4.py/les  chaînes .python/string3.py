phrase=input("saisir une phrase relative au domaine  biomédical : ")
#Afficher la phrase en majuscules.
print(phrase.upper())
#Afficher la phrase en minuscules.
print(phrase.lower())
#Compter le nombre de caractères. 
print(len(phrase))
#Compter le nombre de mots. 
print(len(phrase.split()))
#Compter le nombre de voyelles
voyelle="aeiuoy"
i=0
for c in phrase:
    if c.lower() in voyelle:
       i+=1
print(i)
# Afficher les mots séparément. 
mots=phrase.split()
for mot in mots:
    print(mot)
# Afficher le mot le plus long. 
mots=phrase.split()
mot_long=max(mots,key=len)
print(mot_long)
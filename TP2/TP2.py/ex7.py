N1=input("le nom du 1er personne est ")
N2=input("le nom du 2éme personne est ")
N3=input("le nom du 3éme personne est ")
A1=int(input("l'age du 1er personne est "))
A2=int(input("l'age du 2éme personne est "))
A3=int(input("l'age du 3éme personne est "))
if A1>A2 and A1>A3 :
    print(N1,"est la personne plus agée")
if A2>A1 and A2>A3 :
    print(N2,"est la personne la plus agée")
if A3>A1 and A3>A2 :
    print(N3,"est la personne la plus agée")
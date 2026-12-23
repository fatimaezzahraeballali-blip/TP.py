appareil_1=(72,75,78,80)
appareil_2=(74,76,79,82)
print(appareil_1==appareil_2)
appareil_3=appareil_1+appareil_2
print(appareil_3)
print(appareil_1)
print(appareil_2)

moyenne1=sum(appareil_1)/len(appareil_1)
print(moyenne1)
moyenne2= sum(appareil_2)/len(appareil_2)
print(moyenne2)
if moyenne1>moyenne2 :
    print(appareil_1,"possede la moyenne la plus elevee")
else:
    print(appareil_2,"possede la moyenne la plus elevee")

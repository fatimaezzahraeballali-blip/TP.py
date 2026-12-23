equip=["ECG","IRM","Scanner","Echographe","Moniteur multiparametre"]
print(equip)
equip.append("Defibrillateur")
equip.remove("Scanner")
print("ECG" in equip)
for i in equip:
    if len(i)>8:
        print(i)
print(len(equip))
k=equip.copy
print(equip)
print(k)

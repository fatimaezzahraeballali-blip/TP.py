A=[36.8,37.2,37.0,36.9]
B=[37.1,38.0,37.5,37.3]
m=A+B
print(m)
print(sum(m)/len(m))
print(max(m))
print(min(m))
for i in m:
    if i>37.5:
        print(i)
nouvelle_liste=sorted(m)
print(nouvelle_liste)

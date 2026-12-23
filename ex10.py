ch=input("taper un nombre entier positif : ")
s=0
f=1
for c in ch :
    f=1
    for i in range(1,int(c)+1) :
        f=f*i
    s=s+f
if s==int(ch) :
    print("c'est un nombre fort")
else :
    print("c'est un nombre n'est pas fort")

 
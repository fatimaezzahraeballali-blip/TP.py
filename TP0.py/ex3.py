A=int(input("nombre de bases A : "))
T=int(input("nombre de bases T : "))
G=int(input("nombre de bases G : "))
C=int(input("nombre de bases C : "))
GC = ((G+C)/(A+T+G+C))*100
print("le pourcentage de GC est : ",GC,"%")
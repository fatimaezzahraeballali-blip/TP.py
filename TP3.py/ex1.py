N=int(input("taper un entier : "))
while N<=0:
    N=int(input("donner un N poitif : "))
s=0
i=1
expression=""
while i <= N :
    s=s+1/i
    if   i==1:
     expression="1"
    else:
     expression=expression+"+1/"+str(i)
    i = i + 1
print("s =",expression,"=",round(s,4))

n=int(input("donner un entier : "))
for i in range(2,n+1):
    premier=True
    for j in range(2,i):
        if i%j==0:
            premier=False
            break
    if premier:
        print(i)
q=float(input("la quantite achetee est "))
p=float(input("le prix unitaire est "))
pt=q*p
reduction=pt*15/100
final=pt-reduction
print("le prix totale est ",pt)
print("le prix de reduction ",reduction)
print("le prix final ",final)
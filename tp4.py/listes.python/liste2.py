frequences=[72,75,80,78,85,90,76,82]
print(frequences)
frequences.append(70)
print(frequences)
frequences.sort()
print(frequences)
frequences.sort(reverse=True)
print(frequences)
print(frequences.count(80))
print(90 in frequences)
nouvelle_liste=[f for f in frequences if f>80]
print(nouvelle_liste)
print(sum(frequences)/len(frequences))
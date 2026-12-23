ID=["EQ001","EQ002","EQ003","EQ004","EQ001","EQ005","EQ003"]
print(ID)
esbl = set(ID)
print(esbl)
print(len(esbl))
print(esbl==ID)
for ch in esbl:
    if ID.count(ch)>1:
        print(ch)
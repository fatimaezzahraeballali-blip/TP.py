temperature=[36.8,37.1,37.5,38.2,37.9,37.4]
print(temperature)
print(temperature[0])
print(temperature[-1])
print(temperature[2])
temperature.append(37.2)
print(temperature)
temperature[1]=37.0
print(temperature)
temperature.remove(38.2)
print(temperature)
print(len(temperature))
print(sum(temperature)/len(temperature))
print(max(temperature))
print(min(temperature))
for t in temperature :
    if t>37.5:
        print(t)
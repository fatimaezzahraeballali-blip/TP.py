a=int(input("la valeur de a est: "))
b=int(input("la valeur de b est: "))
c=int(input("la valeur de c est: "))
print(f"l'équation est: {a}x^2 + {b}x + {c} = 0")
if a == 0:
    if b == 0:
        if c == 0:
            print("la solution sont tout les nbrs réels")
        else:
            print("la solution est l'ensemble vide")
    else:
        if c == 0:
            print("la solution est x=0")
        else:
            s = -c / b
            print(f"la solution est x={s}")
else:
    delta = (b ** 2) - (4 * a * c)
    if b==0:
        if c==0:
            print("la solution est x=0")
        else:
            if delta == 0:
                t = -b / (2 * a)
                print(f"la solution est x={t}")
            else:
                if delta > 0:
                    x1 = (-b - (delta ** 0.5)) / (2 * a)
                    x2 = (-b + (delta ** 0.5)) / (2 * a)
                    print(f"les solutions sont {x1} et {x2}")
                else:
                    print("l'équation n'admet pas de solution dans IR")
    else:
        if c == 0:
          delta = (b ** 2) - (4 * a * c)
          if delta == 0:
            t = -b / (2 * a)
            print(f"la solution est x={t}")
          else:
               if delta > 0:
                    x1 = (-b - (delta ** 0.5)) / (2 * a)
                    x2 = (-b + (delta ** 0.5)) / (2 * a)
                    print(f"les solutions sont {x1} et {x2}")
               else:
                    print("l'équation n'admet pas de solution dans IR")
        else:
            delta = (b ** 2) - (4 * a * c)
            if delta == 0:
                t = -b / (2 * a)
                print(f"la solution est x={t}")
            else:
                 if delta > 0:
                  x1 = (-b - (delta ** 0.5)) / (2 * a)
                  x2 = (-b + (delta ** 0.5)) / (2 * a)
                  print(f"les solutions sont {x1} et {x2}")
                 else:
                    print("l'équation n'admet pas de solution dans IR")

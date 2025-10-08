#rozklad čísla na prvočíselný súčin
cislo=int(input("zadaj cislo"))
d=2
while cislo !=1:
    if cislo % d==0:
        cislo //= d
        print(d)
    else:
        d+=1


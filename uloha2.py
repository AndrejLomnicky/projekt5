# z dvojkovej do desiatkovej
cislo=int(input("zadaj cislo: "))
moc_des=1
vysledok=0
while cislo !=0:
    zvysok = cislo % 2
    vysledok += zvysok*moc_des
    moc_des *=2
    cislo //= 10
print(vysledok)
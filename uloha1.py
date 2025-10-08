#premena ktora obsahuje mocninu 10
#aky je zvysok po deleni 1
cislo=int(input("zadaj cislo: "))
moc_des=1
vysledok=0
while cislo !=0:
    zvysok = cislo % 2
    vysledok += zvysok*moc_des
    moc_des *=10
    cislo //= 2
print(vysledok)
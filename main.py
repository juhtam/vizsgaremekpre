#1. Adatok beolvasása listába
szamok = []
with open("data.txt", "r", encoding="UTF-8") as fin:
    for sor in fin:
        szamok.append(int(sor))     

print(szamok)
#2. Adatok átlaga
print(f"Az adatok átlaga:{sum(szamok)/len(szamok):.2f}")

#3. Döntsük el, hogy volt-e 4es
volte4es = False
for szam in szamok:
    if szam == 4:
        volte4es = True

if volte4es:
    print("Volt négyes.")
else:
    print("Nem volt négyes.")
#4. Keressük meg, volt e 5ös



#5. Hány darab kilences volt?

#6. Mennyi a legnagyobb beírt szám

#7. Hanyadik indexen van a legkisebb elem?

#8. Páros számok kiírása paros.txt-be

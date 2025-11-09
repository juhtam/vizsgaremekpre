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
        break

if volte4es:
    print("Volt négyes.")
else:
    print("Nem volt négyes.")
    
#4. Keressük meg, volt e 5ös
volte5os = False
for i in szamok:
    for szam in szamok:
        if szam == 5:
            volte5os = True
            break

print(f"Volt 5-ös, és a {i}. helyen.")


#5. Hány darab kilences volt?
db9 = 0
for szam in szamok:
    if szam == 9:
        db9 += 1

print(f"{db9}db kilenc szám van")

#6. Mennyi a legnagyobb beírt szám

#7. Hanyadik indexen van a legkisebb elem?

#8. Páros számok kiírása paros.txt-be

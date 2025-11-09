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

print(f"{db9} db kilenc szám van")

#6. Mennyi a legnagyobb beírt szám
legnagyobb_beirt_szam = szamok[0]
for i in range(len(szamok)):
    for szam in range(len(szamok)):
        if legnagyobb_beirt_szam < szamok[i]:
            legnagyobb_beirt_szam = szamok[i]
        
print(f"A legnagyobb beírt szám: {legnagyobb_beirt_szam}")

#7. Hanyadik indexen van a legkisebb elem?
minindex = 0

for i in range(len(szamok)):
    if szamok[i] < szamok[minindex]:
        minindex = szamok[i]
    
        
print(f"A legkisebb elem {szamok[minindex]} és a {minindex}. elem")

#8. Páros számok kiírása paros.txt-be
with open("paros.txt", "w", encoding="UTF-8") as fout:
    for szam in szamok:
        if szam % 2 == 0:
            print(szam, file=fout)  

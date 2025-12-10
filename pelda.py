user_szotar = {}

szemely = {
    "Név": "Kis Ferenc",
    "Kor": 25,
    "Telefon": "+0670/8435622",
    "Város": "Budapest"
}

#kiiras kulcsok alapjan
print(szemely["Név"])
print(szemely.get("Kor"))
print(szemely.get("Telefon"))

#ertek valtoztatas
szemely["Kor"] = 26
print(szemely.get("Kor"))

#kulcs érték-pár hozzáadása
szemely["Nem"] = "Férfi"
print(szemely["Nem"])

#kulcs törlése
print(szemely.get("Város"))
del szemely["Város"]
print(szemely.get("Város", "Nincs a szótárban ez a kulcs"))

# in operator
if "Név" in szemely:
    print("A keresett kulcs megtalálható a szótárban!")

if "Bankszámla " not in szemely:
    print("A keresett kulcs nem található!")

#kulcsérték párok elérése
for kulcs, ertek in szemely.items():
    print(f"{kulcs} : {ertek}")
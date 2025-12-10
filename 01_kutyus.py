"""Írj egy programot, amely a felhasználótól bekéri egy kutya nevét,
életkorát, fajtáját, és azt hogy rendelkezik-e érvényes oltással
veszettség ellen! Az adatokat tárolja a program szótárban,
és írja ki a képernyőre az adatszerkezetet!
"""

Név = input("Add meg a kutyusod nevét:")
Életkor = int(input("Add meg a kutyusod életkorát:"))
Fajta = input("Add meg a kutyusod fajtáját:")
Oltás_v = input("Rendelkerik e a kutyusod érvényes veszettség elleni oltással? (i/n) :")
Oltás = Oltás_v == "i" or Oltás_v == "igen"

kutya = {
    "Név" : Név,
    "Életkor" : Életkor,
    "Fajta": Fajta,
    "Oltás" : Oltás
}

for kulcs, ertek in kutya.items():
    print(f"{kulcs} : {ertek}")
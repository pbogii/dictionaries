"""Írj egy programot, amely szótárban tárolja egy macska nevét,
 korát. A felhasználónak legyen lehetősége megváltoztatni az egyik tárolt adatot. 
A program írja ki a felhasználó választása alapján az egyik adatot, 
kérdezze meg, mire módosítsa, végül írja ki a képernyőre a frissített adatszerkezetet!"""

macska = { 
    "név" : "Cirmi",
    "kor" : 1
}
for kulcs, ertek in macska.items():
    print(f"{kulcs} : {ertek}")

for i in range(2):
    valasztas = int(input("Mit szeretnél változtatni? (kor = 1/név = 2) :"))
    név = 2
    kor = 1

    if valasztas == 1:
        macska["kor"] = input("Add meg a macska korát")
        print(macska.get("kor"))

    elif valasztas == 2:
        macska["név"] = input("Add meg a macska nevét")
        print(macska.get("név"))

for kulcs, ertek in macska.items():
    print(f"{kulcs} : {ertek}")



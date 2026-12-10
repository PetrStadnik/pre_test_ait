from datetime import date

from ucitel import Ucitel
from zak import Zak
from trida import Trida

novak = Ucitel("Jan", "Novák", ["matematika", "fyzika"])
svobodova = Ucitel("Eva", "Svobodová", ["čeština"])

petr = Zak("Petr", "Dvořák")
anna = Zak("Anna", "Černá")
tomas = Zak("Tomáš", "Procházka")

# přidávání žáků do třídy
ctvrta_a = Trida("4.A", novak)
print(ctvrta_a.pridej_zaka(petr))
print(ctvrta_a.pridej_zaka(anna))
print(ctvrta_a.pridej_zaka(tomas))
print(ctvrta_a.pridej_zaka(petr))   # Petr už ve třídě je
print(ctvrta_a)
print(novak)

# známkování: žák, předmět, hodnota, popis, datum, váha
prvni = novak.oznamkuj(petr, "matematika", 1, "čtvrtletní písemka", date(2026, 9, 18), 10)
svobodova.oznamkuj(petr, "čeština", 2, "diktát", date(2026, 10, 7), 5)
novak.oznamkuj(petr, "matematika", 3, "zkoušení u tabule", date(2026, 11, 12), 3)
novak.oznamkuj(petr, "fyzika", 2, "laboratorní práce", date(2026, 11, 20), 5)
svobodova.oznamkuj(petr, "čeština", 1, "slohová práce", date(2026, 12, 2), 8)
novak.oznamkuj(petr, "matematika", 4, "domácí úkol", date(2026, 12, 4))   # váha 1
novak.oznamkuj(anna, "matematika", 2, "čtvrtletní písemka", date(2026, 9, 18), 10)
svobodova.oznamkuj(anna, "čeština", 1, "diktát", date(2026, 10, 7), 5)
novak.oznamkuj(anna, "matematika", 1, "zkoušení u tabule", date(2026, 11, 12), 3)

print(prvni)
print(petr.predmety())
for predmet in petr.predmety():
    print(predmet, petr.prumer(predmet))
print(petr.prumer("dějepis"))       # z dějepisu Petr nemá známku

print("Petrovy známky za říjen a listopad:")
for znamka in petr.znamky_v_rozmezi(date(2026, 10, 1), date(2026, 11, 30)):
    print(znamka)

# chybné známkování
try:
    novak.oznamkuj(tomas, "matematika", 6, "test", date(2026, 12, 3))
except ValueError as chyba:
    print("Chyba:", chyba)
try:
    svobodova.oznamkuj(tomas, "matematika", 1, "test", date(2026, 12, 3))
except ValueError as chyba:
    print("Chyba:", chyba)

ctvrta_a.vypis("matematika")

# odebírání a hledání žáků
print(ctvrta_a.odeber_zaka(tomas))
print(ctvrta_a.odeber_zaka(tomas))  # Tomáš už ve třídě není
print(ctvrta_a.pocet_zaku())
print(ctvrta_a.najdi_zaka("Černá"))
print(ctvrta_a.najdi_zaka("Novotný"))
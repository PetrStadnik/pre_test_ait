from datetime import date
from ucitel import Ucitel
from zak import Zak
from trida import Trida

matikar = Ucitel("Pavel", "Kučera", ["matematika", "informatika"])
student1 = Zak("Jakub", "Veselý")
student2 = Zak("Tereza", "Králová")

skupina = Trida("3.B", matikar)
print(skupina.pridej_zaka(student1))
print(skupina.pridej_zaka(student2))
print(skupina.pridej_zaka(student1))
print(skupina)
print(matikar)

z1 = matikar.oznamkuj(student1, "matematika", 1, "pololetní práce", date(2026, 9, 20), 10)
matikar.oznamkuj(student1, "matematika", 3, "úkol", date(2026, 10, 15))
matikar.oznamkuj(student2, "matematika", 2, "pololetní práce", date(2026, 9, 20), 10)

print(z1)
print(student1.predmety())
print("Průměr:", student1.prumer("matematika"))
print("Bez známek:", student1.prumer("dějepis"))

for z in student1.znamky_v_rozmezi(date(2026, 10, 1), date(2026, 10, 31)):
    print("V rozmezí:", z)

try:
    matikar.oznamkuj(student1, "matematika", 6, "chyba", date(2026, 11, 1))
except ValueError as e:
    print("Chyba:", e)

skupina.vypis("matematika")
print(skupina.odeber_zaka(student2))
print(skupina.pocet_zaku())
print(skupina.najdi_zaka("Veselý"))

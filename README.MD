Zadání:

## Struktura projektu

Ve složce `skola` vytvořte čtyři soubory, v každém právě jednu třídu. Známka je samostatná třída, protože kromě hodnoty nese i předmět, váhu, datum, popis a učitele. Pátý soubor `main.py` slouží jen k vyzkoušení.

```
skola/
├── znamka.py   # třída Znamka
├── ucitel.py   # třída Ucitel
├── zak.py      # třída Zak
├── trida.py    # třída Trida
└── main.py     # vyzkoušení, spouští se: python main.py
```

Pravidla:

- Názvy tříd pište bez diakritiky a s velkým počátečním písmenem: `Znamka`, `Ucitel`, `Zak`, `Trida`. Názvy souborů malými písmeny.
- V souborech s třídami není žádný spouštěcí kód (žádné `print` mimo metody). Vše se zkouší v `main.py`.
- Importy jdou jedním směrem: `ucitel.py` a `zak.py` importují `Znamka`, `trida.py` importuje `Zak` a `znamka.py` importuje jen `date` z modulu `datetime`. Kdyby se dva soubory importovaly navzájem (například `znamka.py` a `ucitel.py`), vznikl by kruhový import a program by spadl.

```python
# znamka.py
from datetime import date

# ucitel.py
from znamka import Znamka

# zak.py
from znamka import Znamka

# trida.py
from zak import Zak
```

## Třída Znamka (soubor znamka.py)

Známka nese šest údajů: předmět, hodnotu, popis, za co je, datum, učitele, který ji dal, a váhu. Známky vytváří učitel v metodě `oznamkuj` a žák si je ukládá do seznamu.

Atributy nastavené v `__init__`: `predmet`, `hodnota`, `popis`, `datum`, `ucitel`, `vaha`.

| Metoda | Co dělá | Vrací |
| --- | --- | --- |
| `__init__(self, predmet, hodnota, popis, datum, ucitel, vaha=1)` | zkontroluje hodnotu, váhu a datum a uloží všech šest údajů do atributů; když se váha nezadá, je 1 | nic |
| `__str__(self)` | text pro `print(znamka)` | např. `"matematika 1 (váha 10) – čtvrtletní písemka, 18. 9. 2026, Jan Novák"` |

Kontroly v `__init__`:

- `hodnota` musí být celé číslo od 1 do 5, jinak vyhoďte `ValueError` se srozumitelnou zprávou.
- `vaha` musí být celé číslo od 1 do 10, jinak vyhoďte `ValueError`. Čím vyšší váha, tím víc známka ovlivní průměr (čtvrtletní písemka 10, domácí úkol 1).
- `datum` musí být objekt `date` (ověřte pomocí `isinstance`), jinak vyhoďte `TypeError`. Text jako `"18. 9. 2026"` nejde porovnávat podle času.

Učitele `Znamka` nekontroluje, protože by musela importovat `Ucitel` a vznikl by kruhový import. Stačí, že známku vždy vytváří učitel.

Datum se vytváří jako `date(2026, 9, 18)`, tedy rok, měsíc, den. Data jde porovnávat stejně jako čísla: `date(2026, 9, 18) < date(2026, 10, 1)` je `True`. Ve `__str__` získáte den, měsíc a rok přes `datum.day`, `datum.month` a `datum.year`.

## Třída Ucitel (soubor ucitel.py)

Učitel má jméno, příjmení a seznam předmětů, které učí. Hlavně ale dává známky: každá známka ve škole vzniká přes metodu `oznamkuj`, a to jen z předmětu, který učitel učí.

Atributy nastavené v `__init__`: `jmeno`, `prijmeni` a `predmety` (seznam textů, např. `["matematika", "fyzika"]`).

| Metoda | Co dělá | Vrací |
| --- | --- | --- |
| `__init__(self, jmeno, prijmeni, predmety)` | uloží jméno, příjmení a seznam předmětů | nic |
| `cele_jmeno(self)` | spojí jméno a příjmení | text, např. `"Jan Novák"` |
| `uci(self, predmet)` | zjistí, jestli učitel daný předmět učí | `True` nebo `False` |
| `oznamkuj(self, zak, predmet, hodnota, popis, datum, vaha=1)` | když učitel předmět neučí, vyhodí `ValueError`; jinak vytvoří `Znamka(predmet, hodnota, popis, datum, self, vaha)` a předá ji žákovi přes `zak.pridej_znamku(znamka)` | vytvořenou známku |
| `__str__(self)` | text pro `print(ucitel)` | např. `"Jan Novák (matematika, fyzika)"` |

Hodnotu, váhu a datum kontroluje `Znamka` při vytvoření. Učitel předává známce sám sebe (`self`), aby bylo vidět, kdo ji dal. Ve `__str__` se hodí `", ".join(self.predmety)`.

## Třída Zak (soubor zak.py)

Žák si pamatuje všechny své známky. Umí vybrat známky z jednoho předmětu nebo za zvolené období a spočítat vážený průměr z každého předmětu zvlášť.

Atributy nastavené v `__init__`: `jmeno`, `prijmeni` a `znamky` (na začátku prázdný seznam, později seznam objektů `Znamka`).

| Metoda | Co dělá | Vrací |
| --- | --- | --- |
| `__init__(self, jmeno, prijmeni)` | uloží jméno a příjmení, `znamky` nastaví na `[]` | nic |
| `cele_jmeno(self)` | spojí jméno a příjmení | text, např. `"Petr Dvořák"` |
| `pridej_znamku(self, znamka)` | ověří pomocí `isinstance`, že jde o objekt `Znamka` (jinak `TypeError`), a přidá ho do seznamu `znamky` | nic |
| `znamky_z_predmetu(self, predmet)` | vybere známky z daného předmětu | seznam objektů `Znamka` |
| `predmety(self)` | najde předměty, ze kterých má žák aspoň jednu známku, každý jen jednou, v pořadí první známky | seznam textů, např. `["matematika", "čeština"]` |
| `prumer(self, predmet)` | spočítá vážený průměr známek z daného předmětu, zaokrouhlený na 2 desetinná místa | číslo, např. `1.64`; bez známek z předmětu `None` |
| `znamky_v_rozmezi(self, od, do)` | vybere známky, pro které platí `od <= znamka.datum <= do` (oba dny se počítají); `od` a `do` jsou objekty `date` | seznam objektů `Znamka`; nic nevyhovuje → `[]` |
| `__str__(self)` | text pro `print(zak)` | celé jméno, např. `"Petr Dvořák"` |

Vážený průměr: každou známku vynásobte její váhou, výsledky sečtěte a vydělte součtem váh.

```latex
\text{průměr} = \frac{h_1 v_1 + h_2 v_2 + \dots + h_n v_n}{v_1 + v_2 + \dots + v_n}
```

Příklad: Petr má z matematiky 1 (váha 10), 3 (váha 3) a 4 (váha 1). Vážený průměr je (1 × 10 + 3 × 3 + 4 × 1) / (10 + 3 + 1) = 23 / 14 ≈ 1,64. Obyčejný průměr by byl 2,67, čtvrtletní písemka s velkou váhou tedy průměr výrazně zlepší.

Průměry různých předmětů se nikdy nesmíšejí, stejně jako na vysvědčení má každý předmět vlastní známku. Pozor na dělení nulou, když žák z předmětu ještě nemá žádnou známku.

## Třída Trida (soubor trida.py)

Třída má název, třídního učitele a seznam žáků. Žáky do ní jde přidávat a odebírat a umí spočítat průměr celé třídy z vybraného předmětu.

Atributy nastavené v `__init__`: `nazev` (např. `"4.A"`), `tridni_ucitel` (objekt `Ucitel`) a `zaci` (na začátku prázdný seznam).

| Metoda | Co dělá | Vrací |
| --- | --- | --- |
| `__init__(self, nazev, tridni_ucitel)` | uloží název a třídního učitele, `zaci` nastaví na `[]` | nic |
| `pridej_zaka(self, zak)` | přidá žáka do seznamu; žák, který už ve třídě je, se znovu nepřidá | `True` = přidán, `False` = už tam byl |
| `odeber_zaka(self, zak)` | odebere žáka ze seznamu | `True` = odebrán, `False` = ve třídě nebyl |
| `pocet_zaku(self)` | spočítá žáky ve třídě | číslo |
| `najdi_zaka(self, prijmeni)` | najde prvního žáka se zadaným příjmením | objekt `Zak`, nebo `None` |
| `prumer_tridy(self, predmet)` | spočítá vážený průměr ze všech známek všech žáků v daném předmětu (ne průměr průměrů), zaokrouhlený na 2 desetinná místa | číslo; žádné známky z předmětu → `None` |
| `vypis(self, predmet)` | vypíše pomocí `print` název třídy, třídního učitele a předmět, pak každého žáka s průměrem z předmětu (nebo „bez známek“) a nakonec průměr třídy | nic |
| `__str__(self)` | text pro `print(trida)` | `"Třída 4.A, počet žáků: 3"` |

V `pridej_zaka` ověřte pomocí `isinstance`, že jde opravdu o objekt `Zak`. Pokud ne, metoda vyhodí `TypeError`. `odeber_zaka` nesmí spadnout, když žák ve třídě není: nejdřív to zkontrolujte, teprve potom volejte `remove`.

## Ukázka použití a očekávaný výstup

Zkopírujte tento kód do `main.py` a spusťte ho ve složce `skola` příkazem `python main.py`. Pokud jsou vaše třídy hotové správně, vypíše přesně výstup níže.

```python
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
```

Očekávaný výstup (text chybové zprávy se může lišit):

```
True
True
True
False
Třída 4.A, počet žáků: 3
Jan Novák (matematika, fyzika)
matematika 1 (váha 10) – čtvrtletní písemka, 18. 9. 2026, Jan Novák
['matematika', 'čeština', 'fyzika']
matematika 1.64
čeština 1.38
fyzika 2.0
None
Petrovy známky za říjen a listopad:
čeština 2 (váha 5) – diktát, 7. 10. 2026, Eva Svobodová
matematika 3 (váha 3) – zkoušení u tabule, 12. 11. 2026, Jan Novák
fyzika 2 (váha 5) – laboratorní práce, 20. 11. 2026, Jan Novák
Chyba: Neplatná známka 6, povolené jsou 1 až 5.
Chyba: Eva Svobodová neučí předmět matematika.
Třída 4.A, třídní učitel: Jan Novák, předmět: matematika
- Petr Dvořák: 1.64
- Anna Černá: 1.77
- Tomáš Procházka: bez známek
Průměr třídy: 1.7
True
False
2
Anna Černá
None
```


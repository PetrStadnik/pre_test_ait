Zadání:
## Struktura projektu

Ve složce `skola` vytvořte tři soubory, v každém právě jednu třídu. Čtvrtý soubor `main.py` slouží jen k vyzkoušení.

```
skola/
├── ucitel.py   # třída Ucitel
├── zak.py      # třída Zak
├── trida.py    # třída Trida
└── main.py     # vyzkoušení, spouští se: python main.py
```

Pravidla:

- Názvy tříd pište bez diakritiky a s velkým počátečním písmenem: `Ucitel`, `Zak`, `Trida`. Názvy souborů malými písmeny.
- V souborech s třídami není žádný spouštěcí kód (žádné `print` mimo metody). Vše se zkouší v `main.py`.
- Importy jdou jedním směrem: `zak.py` importuje `Ucitel`, `trida.py` importuje `Zak`, `ucitel.py` neimportuje nic. Kdyby se dva soubory importovaly navzájem, vznikl by kruhový import a program by spadl.

```python
# zak.py
from ucitel import Ucitel

# trida.py
from zak import Zak
```

## Třída Ucitel (soubor ucitel.py)

Učitel má jméno, příjmení a předmět, který učí. Hlavně ale dává známky: každá známka ve škole vzniká přes metodu `oznamkuj`.

Atributy nastavené v `__init__`: `jmeno`, `prijmeni`, `predmet`.

| Metoda | Co dělá | Vrací |
| --- | --- | --- |
| `__init__(self, jmeno, prijmeni, predmet)` | uloží jméno, příjmení a předmět do atributů | nic |
| `cele_jmeno(self)` | spojí jméno a příjmení | text, např. `"Jan Novák"` |
| `oznamkuj(self, zak, hodnota)` | dá žákovi známku tím, že zavolá `zak.pridej_znamku(hodnota, self)` | nic |
| `__str__(self)` | text, který se ukáže při `print(ucitel)` | např. `"Jan Novák (matematika)"` |

Učitel známku sám nekontroluje, kontrolu dělá žák, který ji ukládá. Učitel předává žákovi sám sebe (`self`), aby si žák zapamatoval, kdo mu známku dal.

## Třída Zak (soubor zak.py)

Žák si pamatuje všechny své známky i to, který učitel je dal. Umí spočítat průměr a vybrat známky podle hodnoty nebo podle učitele.

Atributy nastavené v `__init__`: `jmeno`, `prijmeni` a `znamky`. Atribut `znamky` je na začátku prázdný seznam. Každá známka se do něj uloží jako dvojice `(hodnota, ucitel)`, například `(1, novak)`.

| Metoda | Co dělá | Vrací |
| --- | --- | --- |
| `__init__(self, jmeno, prijmeni)` | uloží jméno a příjmení, `znamky` nastaví na `[]` | nic |
| `cele_jmeno(self)` | spojí jméno a příjmení | text, např. `"Petr Dvořák"` |
| `pridej_znamku(self, hodnota, ucitel)` | zkontroluje vstupy a přidá dvojici `(hodnota, ucitel)` do seznamu `znamky` | nic |
| `seznam_znamek(self)` | vybere ze seznamu jen hodnoty známek | seznam čísel, např. `[1, 3, 2]` |
| `prumer(self)` | spočítá průměr všech známek a zaokrouhlí ho na 2 desetinná místa | číslo, např. `1.33`; bez známek `None` |
| `znamky_v_rozmezi(self, od, do)` | vybere známky, pro které platí `od <= známka <= do` (obě meze se počítají) | seznam čísel; nic nevyhovuje → `[]` |
| `znamky_od_ucitele(self, ucitel)` | vybere známky, které dal zadaný učitel | seznam čísel |
| `__str__(self)` | text pro `print(zak)` | `"Petr Dvořák (průměr 2.0)"`, bez známek `"Tomáš Procházka (zatím bez známek)"` |

Kontroly v `pridej_znamku`:

- `hodnota` musí být celé číslo od 1 do 5, jinak metoda vyhodí `ValueError` se srozumitelnou zprávou.
- `ucitel` musí být objekt třídy `Ucitel` (ověřte pomocí `isinstance`), jinak metoda vyhodí `TypeError`. Díky tomu známku nemůže dát nikdo jiný než učitel.

Průměr počítejte jako `sum(hodnoty) / len(hodnoty)`. Pozor na dělení nulou, když žák ještě nemá žádnou známku.

## Třída Trida (soubor trida.py)

Třída má název, třídního učitele a seznam žáků. Žáky do ní jde přidávat a odebírat a umí spočítat průměr celé třídy.

Atributy nastavené v `__init__`: `nazev` (např. `"4.A"`), `tridni_ucitel` (objekt `Ucitel`) a `zaci` (na začátku prázdný seznam).

| Metoda | Co dělá | Vrací |
| --- | --- | --- |
| `__init__(self, nazev, tridni_ucitel)` | uloží název a třídního učitele, `zaci` nastaví na `[]` | nic |
| `pridej_zaka(self, zak)` | přidá žáka do seznamu; žák, který už ve třídě je, se znovu nepřidá | `True` = přidán, `False` = už tam byl |
| `odeber_zaka(self, zak)` | odebere žáka ze seznamu | `True` = odebrán, `False` = ve třídě nebyl |
| `pocet_zaku(self)` | spočítá žáky ve třídě | číslo |
| `najdi_zaka(self, prijmeni)` | najde prvního žáka se zadaným příjmením | objekt `Zak`, nebo `None` |
| `prumer_tridy(self)` | spočítá průměr ze všech známek všech žáků (ne průměr průměrů), zaokrouhlený na 2 desetinná místa | číslo; žádné známky → `None` |
| `vypis(self)` | vypíše pomocí `print` název třídy, třídního učitele, všechny žáky s průměrem a průměr třídy | nic |
| `__str__(self)` | text pro `print(trida)` | `"Třída 4.A, počet žáků: 3"` |

V `pridej_zaka` ověřte pomocí `isinstance`, že jde opravdu o objekt `Zak`. Pokud ne, metoda vyhodí `TypeError`. `odeber_zaka` nesmí spadnout, když žák ve třídě není: nejdřív to zkontrolujte, teprve potom volejte `remove`.


## Ukázka použití a očekávaný výstup

Zkopírujte tento kód do `main.py` a spusťte ho ve složce `skola` příkazem `python main.py`. Pokud jsou vaše třídy hotové správně, vypíše přesně výstup níže.

```python
from ucitel import Ucitel
from zak import Zak
from trida import Trida

novak = Ucitel("Jan", "Novák", "matematika")
svobodova = Ucitel("Eva", "Svobodová", "čeština")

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

# známkování
novak.oznamkuj(petr, 1)
novak.oznamkuj(petr, 3)
svobodova.oznamkuj(petr, 2)
novak.oznamkuj(anna, 1)
svobodova.oznamkuj(anna, 2)
svobodova.oznamkuj(anna, 1)

print(petr.seznam_znamek())
print(petr.prumer())
print(petr.znamky_v_rozmezi(1, 2))
print(petr.znamky_od_ucitele(novak))
print(tomas.prumer())               # Tomáš zatím nemá známku
print(anna)

# neplatná známka
try:
    novak.oznamkuj(tomas, 6)
except ValueError as chyba:
    print("Chyba:", chyba)

ctvrta_a.vypis()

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
[1, 3, 2]
2.0
[1, 2]
[1, 3]
None
Anna Černá (průměr 1.33)
Chyba: Neplatná známka 6, povolené jsou 1 až 5.
Třída 4.A, třídní učitel: Jan Novák
- Petr Dvořák (průměr 2.0)
- Anna Černá (průměr 1.33)
- Tomáš Procházka (zatím bez známek)
Průměr třídy: 1.67
True
False
2
Anna Černá (průměr 1.33)
None
```

from zak import Zak


class Trida:
    def __init__(self, nazev, tridni_ucitel):
        self.nazev = nazev
        self.tridni_ucitel = tridni_ucitel
        self.zaci = []

    def pridej_zaka(self, zak):
        if not isinstance(zak, Zak):
            raise TypeError("Do třídy lze přidat pouze objekt Zak.")

        if zak in self.zaci:
            return False

        self.zaci.append(zak)
        return True

    def odeber_zaka(self, zak):
        if zak not in self.zaci:
            return False

        self.zaci.remove(zak)
        return True

    def pocet_zaku(self):
        return len(self.zaci)

    def najdi_zaka(self, prijmeni):
        for zak in self.zaci:
            if zak.prijmeni == prijmeni:
                return zak
        return None

    def prumer_tridy(self, predmet):
        vsechny_znamky = []
        for zak in self.zaci:
            vsechny_znamky.extend(zak.znamky_z_predmetu(predmet))

        if not vsechny_znamky:
            return None

        soucet_vah = sum(znamka.vaha for znamka in vsechny_znamky)
        vazeny_soucet = sum(
            znamka.hodnota * znamka.vaha for znamka in vsechny_znamky
        )
        return round(vazeny_soucet / soucet_vah, 2)

    def vypis(self, predmet):
        print(
            f"Třída {self.nazev}, třídní učitel: "
            f"{self.tridni_ucitel.cele_jmeno()}, předmět: {predmet}"
        )

        for zak in self.zaci:
            prumer = zak.prumer(predmet)
            if prumer is None:
                print(f"- {zak.cele_jmeno()}: bez známek")
            else:
                print(f"- {zak.cele_jmeno()}: {prumer}")

        print(f"Průměr třídy: {self.prumer_tridy(predmet)}")

    def __str__(self):
        return f"Třída {self.nazev}, počet žáků: {self.pocet_zaku()}"

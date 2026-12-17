from zak import Zak


class Trida:
    def __init__(self, nazev, tridni_ucitel):
        self.nazev = nazev
        self.tridni_ucitel = tridni_ucitel
        self.zaci = []

    def pridej_zaka(self, zak):
        if not isinstance(zak, Zak):
            raise TypeError("Žák musí být objekt třídy Zak.")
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

        soucet_hodnot = sum(z.hodnota * z.vaha for z in vsechny_znamky)
        soucet_vah = sum(z.vaha for z in vsechny_znamky)
        return round(soucet_hodnot / soucet_vah, 2)

    def vypis(self, predmet):
        print(f"Třída {self.nazev}, třídní učitel: {self.tridni_ucitel.cele_jmeno()}, předmět: {predmet}")
        for zak in self.zaci:
            prumer_zaka = zak.prumer(predmet)
            vysledek = prumer_zaka if prumer_zaka is not None else "bez známek"
            print(f"  - {zak.cele_jmeno()}: {vysledek}")

        celkovy_prumer = self.prumer_tridy(predmet)
        prumer_text = celkovy_prumer if celkovy_prumer is not None else "bez známek"
        print(f"Průměr třídy: {prumer_text}")

    def __str__(self):
        return f"Třída {self.nazev}, počet žáků: {self.pocet_zaku()}"

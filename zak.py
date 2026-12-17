from znamka import Znamka


class Zak:
    def __init__(self, jmeno, prijmeni):
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.znamky = []

    def cele_jmeno(self):
        return f"{self.jmeno} {self.prijmeni}"

    def pridej_znamku(self, znamka):
        if not isinstance(znamka, Znamka):
            raise TypeError("Známka musí být objekt třídy Znamka.")
        self.znamky.append(znamka)

    def znamky_z_predmetu(self, predmet):
        return [z for z in self.znamky if z.predmet == predmet]

    def predmety(self):
        vysledek = []
        for z in self.znamky:
            if z.predmet not in vysledek:
                vysledek.append(z.predmet)
        return vysledek

    def prumer(self, predmet):
        znamky_predmetu = self.znamky_z_predmetu(predmet)
        if not znamky_predmetu:
            return None

        soucet_hodnot = sum(z.hodnota * z.vaha for z in znamky_predmetu)
        soucet_vah = sum(z.vaha for z in znamky_predmetu)
        return round(soucet_hodnot / soucet_vah, 2)

    def znamky_v_rozmezi(self, od, do):
        return [z for z in self.znamky if od <= z.datum <= do]

    def __str__(self):
        return self.cele_jmeno()

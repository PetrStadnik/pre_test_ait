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
            raise TypeError("Lze přidat pouze objekt Znamka.")
        self.znamky.append(znamka)

    def znamky_z_predmetu(self, predmet):
        return [znamka for znamka in self.znamky if znamka.predmet == predmet]

    def predmety(self):
        vysledek = []
        for znamka in self.znamky:
            if znamka.predmet not in vysledek:
                vysledek.append(znamka.predmet)
        return vysledek

    def prumer(self, predmet):
        znamky = self.znamky_z_predmetu(predmet)
        if not znamky:
            return None

        soucet_vah = sum(znamka.vaha for znamka in znamky)
        vazeny_soucet = sum(znamka.hodnota * znamka.vaha for znamka in znamky)
        return round(vazeny_soucet / soucet_vah, 2)

    def znamky_v_rozmezi(self, od, do):
        return [
            znamka for znamka in self.znamky
            if od <= znamka.datum <= do
        ]

    def __str__(self):
        return self.cele_jmeno()
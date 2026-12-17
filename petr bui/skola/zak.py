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
            raise TypeError("Musí se jednat o objekt Znamka.")

        self.znamky.append(znamka)

    def znamky_z_predmetu(self, predmet):
        return [
            z for z in self.znamky
            if z.predmet == predmet
        ]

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

        soucet = sum(z.hodnota * z.vaha for z in znamky)
        vahy = sum(z.vaha for z in znamky)

        return round(soucet / vahy, 2)

    def znamky_v_rozmezi(self, od, do):
        return [
            z for z in self.znamky
            if od <= z.datum <= do
        ]

    def __str__(self):
        return self.cele_jmeno()

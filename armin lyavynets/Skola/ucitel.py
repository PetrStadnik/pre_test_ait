from znamka import Znamka


class Ucitel:
    def __init__(self, jmeno, prijmeni, predmety):
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.predmety = predmety

    def cele_jmeno(self):
        return f"{self.jmeno} {self.prijmeni}"

    def uci(self, predmet):
        return predmet in self.predmety

    def oznamkuj(self, zak, predmet, hodnota, popis, datum, vaha=1):
        if not self.uci(predmet):
            raise ValueError(
                f"{self.cele_jmeno()} neučí předmět {predmet}."
            )

        znamka = Znamka(
            predmet, hodnota, popis, datum, self, vaha
        )

        zak.pridej_znamku(znamka)
        return znamka

    def __str__(self):
        return f"{self.cele_jmeno()} ({', '.join(self.predmety)})"

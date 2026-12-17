from datetime import date


class Znamka:
    def __init__(self, predmet, hodnota, popis, datum, ucitel, vaha=1):
        if not isinstance(hodnota, int) or isinstance(hodnota, bool) or not 1 <= hodnota <= 5:
            raise ValueError(f"Neplatná známka {hodnota}, povolené jsou 1 až 5.")

        if not isinstance(vaha, int) or isinstance(vaha, bool) or not 1 <= vaha <= 10:
            raise ValueError(f"Neplatná váha {vaha}, povolené jsou 1 až 10.")

        if not isinstance(datum, date):
            raise TypeError("Datum musí být objekt typu date.")

        self.predmet = predmet
        self.hodnota = hodnota
        self.popis = popis
        self.datum = datum
        self.ucitel = ucitel
        self.vaha = vaha

    def __str__(self):
        jmeno_ucitele = self.ucitel.cele_jmeno()
        return (
            f"{self.predmet} {self.hodnota} (váha {self.vaha}) – "
            f"{self.popis}, {self.datum.day}. {self.datum.month}. "
            f"{self.datum.year}, {jmeno_ucitele}"
        )

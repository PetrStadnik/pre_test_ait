from datetime import date


class Znamka:
    def __init__(self, predmet, hodnota, popis, datum, ucitel, vaha=1):
        # Kontrola hodnoty známky
        if not isinstance(hodnota, int) or isinstance(hodnota, bool) or not 1 <= hodnota <= 5:
            raise ValueError(
                f"Neplatná známka {hodnota}, povolené jsou 1 až 5."
            )

        # Kontrola váhy
        if not isinstance(vaha, int) or isinstance(vaha, bool) or not 1 <= vaha <= 10:
            raise ValueError(
                f"Neplatná váha {vaha}, povolené jsou 1 až 10."
            )

        # Kontrola data
        if not isinstance(datum, date):
            raise TypeError("Datum musí být objekt date.")

        self.predmet = predmet
        self.hodnota = hodnota
        self.popis = popis
        self.datum = datum
        self.ucitel = ucitel
        self.vaha = vaha

    def __str__(self):
        return (
            f"{self.predmet} {self.hodnota} (váha {self.vaha}) – "
            f"{self.popis}, {self.datum.day}. "
            f"{self.datum.month}. {self.datum.year}, "
            f"{self.ucitel.cele_jmeno()}"
        )

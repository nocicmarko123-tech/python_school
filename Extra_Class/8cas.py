class Restoran:
    def __init__(self, ime, tip_kuhinje):
        self.ime = ime
        self.tip_kuhinje = tip_kuhinje
        self.broj_gostiju = 12345

    def opisi_restoran(self):
        print(f"{self.ime} je restoran i {self.tip_kuhinje} tip i uslužio je  {self.broj_gostiju} gostiju.")

    def otvoreni_restoran(self):
        print(f"{self.ime} je otvoren")

    def uvecaj_broj_gostiju(self, dnevni_broj_gostiju):
        broj_gostiju += dnevni_broj_gostiju
        print(f"Ukupan broj gostiju: {broj_gostiju}")
def unos():
    ime = input("Unesite ime restorana: ")
    tip_kuhinje = input("Unesite tip kuhinje: ")
    return (ime, tip_kuhinje)

restoran = Restoran(*unos())
restoran.opisi_restoran()
restoran.otvoreni_restoran()
dnevni_broj_gostiju = int(input("Dnevni broj gostiju:   "))
restoran.uvecaj_broj_gostiju(dnevni_broj_gostiju)
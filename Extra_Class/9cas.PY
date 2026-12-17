class Auto:
    """Klasa koja predstavlja automobil."""
    def __init__(self, *unos1):
        """Inicializacija atributa koji opisuju auto."""
        self.proizvodjac = proizvodjac
        self.model = model
        self.kilometara = 12345

    def opisi_auto():
        """Prikazuje osnovne podatke automobila."""
        print(f" Auto je {self.proizvodjac} , model {self.model} ")
    
    def godiste_kilometar (self, kilometar, godine):
        """Prikazuje godiste automobila."""
        print(f"Auto ima {2026 - godine} godina.")
        print(f"I presao je {kilometar + self.kilometara}")

def unos1():
    proizvodjac = input()
    model = input()
    return (proizvodjac,model)

def unos2():
    godine = int(input())
    kilometar = int(input())
    return (godine, kilometar)


moj_auto = Auto(*unos1)
moj_auto.opisi_auto()
moj_auto.godiste(*unos2)

komsijin_auto = Auto(*unos1)
komsijin_auto.opisi_auto()
komsijin_auto.godiste(*unos2)
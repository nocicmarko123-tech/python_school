class Pas:
    def __init__(self,ime,rasa,godine):
        self.ime = ime
        self.rasa = rasa
        self.godine = godine
    def laj(self):
        print(f"{self.ime},{self.rasa}, kaže:av,av!")
        
    def starost(self):
        print(f"{self.ime} ima {self.godine} godina")

moj_pas = Pas(ime = "Bobi", rasa = "rotvajler", godine = 3)
tvoj_pas = Pas(ime = "Rubi", rasa = "pupi", godine = 5) 

moj_pas.laj()
moj_pas.starost()
tvoj_pas.laj()
tvoj_pas.starost()
# import math: .ceil(broj) = na viši; .floor(broj) = na manji
def konacna_brzina(**recnik_unosa):
    krajna = brzina + ubrzanje * vreme_ubrzanja
    zavrsetak = {
                "Ime" : ime,
                "Krajna brzina" : krajna,
                }
    return zavrsetak

ime = str(input())
brzina = float(input())
ubrzanje = float(input())
vreme_ubrzanja = float(input())

recnik_unos = {
                "Ime" : ime,
                "brzina" : brzina,
                "a" : ubrzanje,
                "t" : vreme_ubrzanja,
                }

zavrsetak = konacna_brzina(**recnik_unos)

print(zavrsetak)
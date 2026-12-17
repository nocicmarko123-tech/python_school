#if not,if in; ==; torka nepromenjiva lista; 
proizvod=[]
for i in range(4):
    naziv=input()
    cena=float(input())
    kolicina=int(input())

    p=(naziv,cena,kolicina)
    proizvod.append(p)

for naziv,cena,kolicina in proizvod:
    vrednost=cena*kolicina
    print(naziv)
    print(cena)
    print(kolicina)
    print(vrednost)‚‚
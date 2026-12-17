sigurni = {
    "Darija Dimitrijevic",
    "Mila Petrović",
    "Dunja Stojilkovic",
    "Janja Stanojevic",
    "Lazar Petkovic",
    "Lazar Petrovic",
    "Jovan Nesic",
    "Relja Ristic",
    }

datum = int(input("Unesi datum rodjendana: "))
sati = int(input("Unesi vreme rodjendana: "))
mesto = input("Unesi mesto rodjendana: ")

for k in sigurni:
    print(f"{k.title()} pozivam te na moj 14. rodjendan {datum}.marta u {sati}h u {mesto.title()}. Vidimo se!")
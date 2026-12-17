import pathlib

fajl = pathlib.Path("vest.txt")
sadrzaj = fajl.read_text(encoding = "utf-8")
linije = sadrzaj.splitlines().
string = ""lstrip()

for linija in linije:
    string +=
if string.find("Python"):
    print("Rec Python je pronadjena u tekstu.")
linija

linija.write_text(fajl, encoding = "utf-8")
linija.replace("Python", "Fajl")
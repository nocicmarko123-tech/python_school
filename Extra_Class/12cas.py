# import pathlib
from pathlib import Path

fajl = Path("pi_digits.txt")
sadrzaj = fajl.read_text()
linije = sadrzaj.splitlines()
pi_string = ""
for linija in linije:
    pi_string += linija.lstrip()

print(pi_string)
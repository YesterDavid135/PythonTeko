## A
def ist_primzahl(zahl):
    if zahl < 2:
        return False
    teiler = 2
    # Loop um alle teiler zu prüfen
    while teiler * teiler <= zahl:
        if zahl % teiler == 0:
            return False
        teiler += 1
    return True


## B
def primzahlen(start, ende):
    liste = []
    for zahl in range(start, ende + 1):
        if ist_primzahl(zahl):
            liste.append(zahl)
    return liste


## C
def input_number(text):
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")


start = input_number("Startwert: ")
end = input_number("Endwert: ")
while start >= end:
    print("Der Startwert muss kleiner als der Endwert sein.")
    start = input_number("Startwert: ")
    end = input_number("Endwert: ")

list = primzahlen(start, end)
print(f"Primzahlen von {start} bis {end}:")
for i in range(len(list)):
    print(f"{list[i]:>6}", end="")
    if (i + 1) % 10 == 0:   # nach 10 Zahlen neue Zeile
        print()
if len(list) % 10 != 0:
    print()




## D
print("d) Anzahl Primzahlen bis 10 000:", len(primzahlen(1, 10000)))

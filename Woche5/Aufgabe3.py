lap = {"Ana", "Ben", "Cem", "Dana", "Eli"}
datenbanken = {"Ben", "Dana", "Fiona", "Gian"}

## A
print("a) Beide:", sorted(lap & datenbanken))

## B
print("b) Nur LAP:", sorted(lap - datenbanken))

## C
print("c) Mindestens eines:", sorted(lap | datenbanken))

## D
print("d) Genau eines:", sorted( lap ^ datenbanken))

## E
lap.add("Fiona")
print("e) Anzahl in LAP:", len(lap))


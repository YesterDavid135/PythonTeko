## A
def preis(netto, menge=1, *, rabatt=0.0, mwst=0.081):
    brutto = netto * menge * (1 - rabatt) * (1 + mwst)
    return round(brutto * 20) / 20 # Auf 5 Rappen runden


print(preis(100))                                 # nur Position
print(preis(100, 2))                 # zwei Positionen
print(preis(100, 2, rabatt=0.1))     # Position + Schlüsselwort
print(preis(netto=19.90, menge=3, mwst=0.026))    # nur Schlüsselwörter




## B
# Korrigiert: None als Standardwert, neue Liste bei jedem Aufruf
def merke(wert, speicher=None):
    if speicher is None:
        speicher = []
    speicher.append(wert)
    return speicher


a = merke(1)
b = merke(2)
print(a, b, a is b)
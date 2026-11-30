import math


## Kreis
def circle_area(r: float) -> float:
    """Fläche eines Kreises."""
    return math.pi * r ** 2


def circle_perimeter(r: float) -> float:
    """Umfang eines Kreises."""
    return 2 * math.pi * r


## Rechteck
def rectangle_area(a: float, b: float) -> float:
    """Fläche eines Rechtecks."""
    return a * b


def rectangle_perimeter(a: float, b: float) -> float:
    """Umfang eines Rechtecks."""
    return 2 * (a + b)


## Gleichschenkliges Dreieck
def triangle_height(c: float, s: float) -> float:
    """Höhe mit Pythagoras. Fehler, wenn Schenkel <= Basis / 2."""
    if s <= c / 2:
        raise ValueError("Unmögliches Dreieck")
    return math.sqrt(s ** 2 - (c / 2) ** 2)


def triangle_area(c: float, s: float) -> float:
    """Fläche eines gleichschenkligen Dreiecks."""
    return c * triangle_height(c, s) / 2


def triangle_perimeter(c: float, s: float) -> float:
    """Umfang eines gleichschenkligen Dreiecks."""
    return c + 2 * s


## Ausgabe als Tabelle
print(f"{'Figur':<10}{'Werte':<16}{'Fläche':>10}{'Umfang':>10}")
print("-" * 46)
print(f"{'Kreis':<10}{'r=3':<16}{circle_area(3):>10.2f}{circle_perimeter(3):>10.2f}")
print(f"{'Rechteck':<10}{'a=4, b=2.5':<16}{rectangle_area(4, 2.5):>10.2f}{rectangle_perimeter(4, 2.5):>10.2f}")

# Unmögliches Dreieck
for c, s in [(6, 5), (6, 2)]:
    werte = f"c={c}, s={s}"
    try:
        print(f"{'Dreieck':<10}{werte:<16}{triangle_area(c, s):>10.2f}{triangle_perimeter(c, s):>10.2f}")
    except ValueError:
        print(f"{'Dreieck':<10}{werte:<16}{'unmöglich':>20}")

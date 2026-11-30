import math


## Kreis
def circle_area(radius: float) -> float:
    """Gibt die Fläche eines Kreises mit dem Radius radius zurück."""
    return math.pi * radius ** 2


def circle_perimeter(radius: float) -> float:
    """Gibt den Umfang eines Kreises mit dem Radius radius zurück."""
    return 2 * math.pi * radius


## Rechteck
def rectangle_area(width: float, height: float) -> float:
    """Gibt die Fläche eines Rechtecks mit Breite width und Höhe height zurück."""
    return width * height


def rectangle_perimeter(width: float, height: float) -> float:
    """Gibt den Umfang eines Rechtecks mit Breite width und Höhe height zurück."""
    return 2 * (width + height)


## Gleichschenkliges Dreieck
def triangle_height(base: float, leg: float) -> float:
    """Berechnet die Höhe eines gleichschenkligen Dreiecks mit Pythagoras.

    Die Höhe teilt die Basis in zwei Hälften: h = sqrt(leg² - (base/2)²).
    Löst einen ValueError aus, wenn leg <= base / 2 ist, weil sich die
    beiden Schenkel dann nicht treffen und es kein Dreieck gibt.
    """
    if leg <= base / 2:
        raise ValueError(
            f"Unmögliches Dreieck: Schenkel {leg} muss größer als Basis/2 = {base / 2} sein."
        )
    return math.sqrt(leg ** 2 - (base / 2) ** 2)


def triangle_area(base: float, leg: float) -> float:
    """Gibt die Fläche eines gleichschenkligen Dreiecks zurück (Basis * Höhe / 2)."""
    return base * triangle_height(base, leg) / 2


def triangle_perimeter(base: float, leg: float) -> float:
    """Gibt den Umfang eines gleichschenkligen Dreiecks zurück (Basis + 2 * Schenkel).

    Löst einen ValueError aus, wenn das Dreieck unmöglich ist.
    """
    triangle_height(base, leg)  # prüft, ob das Dreieck existiert
    return base + 2 * leg


## Ausgabe
def print_row(name: str, values: str, area: float, perimeter: float) -> None:
    """Gibt eine Tabellenzeile mit zwei Nachkommastellen aus."""
    print(f"{name:<14}{values:<22}{area:>10.2f}{perimeter:>10.2f}")


"""Berechnet Beispielwerte und gibt sie als Tabelle aus."""
print(f"{'Figur':<14}{'Werte':<22}{'Fläche':>10}{'Umfang':>10}")
print("-" * 56)

radius = 3
print_row("Kreis", f"r = {radius}", circle_area(radius), circle_perimeter(radius))

width, height = 4, 2.5
print_row("Rechteck", f"a = {width}, b = {height}",
          rectangle_area(width, height), rectangle_perimeter(width, height))

# zweites Dreieck ist unmöglich (Schenkel 2 <= Basis/2 = 3)
for base, leg in [(6, 5), (6, 2)]:
    values = f"c = {base}, s = {leg}"
    try:
        print_row("Dreieck", values,
                  triangle_area(base, leg), triangle_perimeter(base, leg))
    except ValueError:
        print(f"{'Dreieck':<14}{values:<22}{'unmöglich':>20}")



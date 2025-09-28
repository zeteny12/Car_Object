# Definiálj egy Car nevű osztályt, mely négy adattaggal rendelkezik:
class Car():
    plate : str
    manufacturer : str
    year : int
    automatic : bool
    # Definiáld az osztály __init__() metódusát (konstruktorát) olyan módon, hogy azzal mind a négy adattagnak értéket adhassunk
    # Módosítsd úgy a konstruktort, hogy a year attribútum alapértelmezett értéke 2022 legyen
    # Class konstruktor
    def __init__(self, plate : str, manufacturer : str, automatic : bool, year : int = 2022):
        self.plate = plate
        self.manufacturer = manufacturer
        self.year = year
        self.automatic = automatic


    # Definiáld az osztály __str__() metódusát olyan módon, hogy az egy [<plate>] - <manufacturer> (<year>), <'automatic'/'manual'> formátumú sztringet adjon vissza
    def __str__(self)->str:
        return f"[{self.plate}] - {self.manufacturer} ({self.year}), {'automatic' if self.automatic else 'manual'}"


    # Definiáld az osztály __repr__() metódusát olyan módon, hogy a négy attribútumot tartalmazó, szóközökkel és vesszőkkel elválasztott sztringet adjon vissza
    def __repr__(self)->str:
        return f"{self.plate}, {self.manufacturer}, {self.year}, {self.automatic}"


    # Definiáld az osztály __eq__() metódusát olyan módon, hogy két Car objektum akkor és csak akkor legyen azonos, ha a rendszámuk, a gyártójuk és az évjáratuk is megegyezik
    def __eq__(self, other)->bool:
        if isinstance(other, self.__class__):
            return (self.plate == other.plate
                    and self.manufacturer == other.manufacturer
                    and self.year == other.year)
        else:
            return False


    # Definiáld az osztály __hash__() metódusát olyan módon, hogy az __eq__() metódusnak megfelelően működjön
    def __hash__(self)->int:
        return (self.plate, self.manufacturer, self.year).__hash__()


    # Definiáld az osztály egy tetszőleges összehasonlító metódusát olyan módon, hogy a példányai összehasonlíthatók legyenek egymással a következő szempontok szerint:
    """
    1, gyártási év (csökkenő sorrend)
    2, gyártó (növekvő sorrend)
    3, rendszám (növekvő sorrend)
    """
    def __lt__(self, other):
        if isinstance(other, Car):
            if  self.year == other.year:
                if self.manufacturer == other.manufacturer:
                    return self.plate < other.plate
                else:
                    return self.manufacturer < other.manufacturer
            else:
                return self.year > other.year


# Main
if __name__ == '__main__':
    car1 = Car('JVF-145', 'Suzuki', False, 2005 )
    car2 = Car('IBA-573', 'Suzuki', False, 2002 )
    car3 = Car('KH-DA-666', 'Mazda', True)
    car4 = Car('JVF-145', 'Suzuki', True, 2005)     # Ugyan az, mint a 'car1'

    print(car3)                         #__str__()
    print(repr(car2))                   #__repr__()
    print(car1 == car4)                 #__eq__()
    print(car2 == car3)                 #__eq__()
    print(hash(car1) == hash(car3))     #__hash__()
    print(hash(car1) == hash(car4))     #__hash__()

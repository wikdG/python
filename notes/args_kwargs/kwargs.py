"""Keyword arguments"""

def add(*args):
    return sum(args)


def calculate(n, **kwargs):
    n += kwargs["add"]
    n -= kwargs["subtract"]
    n *= kwargs["multiply"]
    n /= kwargs["divide"]
    return n
    

class Car:
    def __init__(self, **kw):
        self.make = kw.get("make")
        self.model = kw.get("model")
        self.year = kw.get("year")
        self.color = kw.get("color")
        self.doors = kw.get("doors")
        self.seats = kw.get("seats")

    def __str__(self):
        return f"Make = {self.make}, Model = {self.model}, Year = {self.year}, Color = {self.color}"

if __name__ == "__main__":
    print(add(1, 2, 3, 4, 1, 2, 3, 4))
    print(calculate(4, add=4, multiply=5, subtract=4, divide=2))
    car = Car(make="Toyota", model="Camry", color="red")
    print(car)
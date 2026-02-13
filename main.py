class Human:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name


class Auto:
    def __init__(self, brand):
        self.brand = brand
        self.passengers = []

    def add_passenger(self, *args):
        for passenger in args:
            self.passengers.append(passenger)

    def print_passengers_names(self):
        if self.passengers:
            print(f"Names of {self.brand} passengers:")
            for passenger in self.passengers:
                print(f"- {passenger.name}")
        else:
            print(f"There are no passengers in {self.brand}")


mila = Human("Mila")
oksana = Human("Oksana")
oleksandr_1 = Human("Oleksandr 1")
oleksandr_2 = Human("Oleksandr 2")
maksem = Human("Maksem")
alina = Human("Alina")

car = Auto("Trolleybus")

car.add_passenger(mila, oksana, oleksandr_1, oleksandr_2, maksem, alina)
car.print_passengers_names()
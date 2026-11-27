class Bus:
    def __init__(self, number, route, total_seats):
        self.number = number
        self.route = route
        self.total_seats = total_seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_seat(self):
        if self.available_seats() > 0:
            self.booked_seats = self.booked_seats + 1
            return True
        else:
            return False

class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus

class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []

system = BusSystem()

b1 = Bus(101, "Dhaka-Ctg", 2)
p1 = Passenger("Amena", "01711111111", b1)

system.buses.append(b1)
system.passengers.append(p1)

print(len(system.buses))
print(len(system.passengers))
print(system.buses[0].route)
print(system.passengers[0].name)
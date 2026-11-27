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

class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        if self.username == username and self.password == password:
            return True
        else:
            return False

class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []
        self.is_admin = False

    def login_admin(self, admin, username, password):
        if admin.login(username, password):
            self.is_admin = True
            return True
        else:
            return False

    def add_bus(self, number, route, seats):
        if self.is_admin == False:
            print("Only admin can add bus")
            return False

        new_bus = Bus(number, route, seats)
        self.buses.append(new_bus)
        print("Bus added successful")
        return True

system = BusSystem()
admin = Admin("admin", "1234")

print(system.add_bus(101, "Dhaka-Ctg", 40))
print(len(system.buses))
print(system.login_admin(admin, "admin", "wrong"))
print(system.login_admin(admin, "admin", "1234"))

print(system.add_bus(101, "Dhaka-Ctg", 40))
print(len(system.buses))
print(system.buses[0].route)
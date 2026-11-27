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
    FARE = 500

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

    def logout_admin(self):
        self.is_admin = False

    def add_bus(self, number, route, seats):
        if self.is_admin == False:
            print("Only admin can add bus")
            return False

        new_bus = Bus(number, route, seats)
        self.buses.append(new_bus)
        print("Bus added successful")
        return True

    def find_bus(self, bus_number):
        for b in self.buses:
            if b.number == bus_number:
                return b
        return None

    def book_ticket(self, bus_number, name, phone):
        bus = self.find_bus(bus_number)

        if bus == None:
            print("Bus not found")
            return False

        if bus.book_seat() == False:
            print("No seats available")
            return False

        p = Passenger(name, phone, bus)
        self.passengers.append(p)

        print("Ticket booked successful")
        print("--- Ticket ---")
        print("Name:", p.name)
        print("Phone:", p.phone)
        print("Bus Number:", bus.number)
        print("Route:", bus.route)
        print("Fare: ৳" + str(BusSystem.FARE))
        return True

    def show_buses(self):
        if len(self.buses) == 0:
            print("No buses available")
            return

        for b in self.buses:
            print("Bus Number:", b.number)
            print("Route:", b.route)
            print("Available Seats:", b.available_seats())
            print()

system = BusSystem()
admin = Admin("admin", "1234")

def admin_menu():
    while system.is_admin == True:
        print()
        print("--- Admin Menu ---")
        print("1. Add Bus")
        print("2. View All Buses")
        print("3. Logout")
        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                number = int(input("Bus number: "))
                route = input("Route: ")
                seats = int(input("Total seats: "))
                system.add_bus(number, route, seats)
            except ValueError:
                print("Please enter numbers for bus number and seats")

        elif choice == "2":
            system.show_buses()
        elif choice == "3":
            system.logout_admin()
            print("Logged out")
        else:
            print("Invalid choice, try again")

while True:
    print()
    print("--- User Menu ---")
    print("1. Admin Login")
    print("2. Book Ticket")
    print("3. View Buses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        if system.login_admin(admin, username, password):
            print("Login successful")
            admin_menu()
        else:
            print("Invalid username or password")

    elif choice == "2":
        try:
            bus_number = int(input("Bus number: "))
            name = input("Your name: ")
            phone = input("Your phone: ")
            system.book_ticket(bus_number, name, phone)
        except ValueError:
            print("Please enter a number for bus number")

    elif choice == "3":
        system.show_buses()
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice, try again")
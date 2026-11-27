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
            print("Only admin can add a bus")
            return False

        if self.find_bus(number) != None:
            print("Error: Bus number", number, "already exists")
            return False

        if seats <= 0:
            print("Error: Seats must be more than 0")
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
            print("Error: Bus not found. Please check the bus number")
            return False

        if bus.book_seat() == False:
            print("Sorry, no seats available on this bus")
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

def read_number(message):
    while True:
        text = input(message).strip()
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("Invalid input. Please enter a number greater than 0")

def read_text(message):
    while True:
        text = input(message).strip()
        if text != "":
            return text
        print("This field cannot be empty. Please try again")

def read_phone():
    while True:
        phone = input("Your phone (11 digits, like 01711111111): ").strip()
        if phone.isdigit() and len(phone) == 11 and phone.startswith("01"):
            return phone
        print("Invalid phone number. It must be 11 digits and start with 01")

system = BusSystem()
admin = Admin("admin", "1234")

def admin_menu():
    while system.is_admin == True:
        print()
        print("--- Admin Menu ---")
        print("1. Add Bus")
        print("2. View All Buses")
        print("3. Logout")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            number = read_number("Bus number: ")
            route = read_text("Route: ")
            seats = read_number("Total seats: ")
            system.add_bus(number, route, seats)

        elif choice == "2":
            system.show_buses()
        elif choice == "3":
            system.logout_admin()
            print("Logged out successful")
        else:
            print("Invalid choice. Please enter 1, 2 or 3")

while True:
    print()
    print("--- User Menu ---")
    print("1. Admin Login")
    print("2. Book Ticket")
    print("3. View Buses")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()
    if choice == "1":
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        if system.login_admin(admin, username, password):
            print("Login successful")
            admin_menu()
        else:
            print("Invalid username or password. Please try again")

    elif choice == "2":
        bus_number = read_number("Bus number: ")
        name = read_text("Your name: ")
        phone = read_phone()
        system.book_ticket(bus_number, name, phone)

    elif choice == "3":
        system.show_buses()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3 or 4")
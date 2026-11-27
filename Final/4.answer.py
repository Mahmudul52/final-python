class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        if self.username == username and self.password == password:
            return True
        else:
            return False

admin = Admin("admin", "1234")

print(admin.login("admin", "1234"))
print(admin.login("admin", "wrong"))
print(admin.login("user", "1234"))
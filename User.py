class Users:

    def __init__(self, name, email_address, drivers_license_number):
        self.name = name
        self.email_address = email_address
        self.drivers_license_number = drivers_license_number
    
    def __str__(self):
        return f"My name is {self.name}, my email address is: {self.email_address}, and my License number is: {self.drivers_license_number}"
Adam = Users("Adam", "email.gmail.com", "123456")
Jake = Users("Jake", "Jake@gmail.com", "098776")

# print(Adam)
print(Jake)
# your User class goes here
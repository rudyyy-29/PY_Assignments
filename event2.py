class Participant:
    def __init__(self, name, reg_no, reg_fees):
        self.name = name
        self.reg_no = reg_no
        self.reg_fees = reg_fees

        if reg_fees >= 10000:
            self.category = "VIP"
        else:
            self.category = "Regular"

    def __str__(self):
        return (f"Name: {self.name}\n"
                f"Reg No: {self.reg_no}\n"
                f"Fees: {self.reg_fees}\n" 
                f"Category: {self.category}\n")


class Event:
    def __init__(self):
        self.participants = []

    def add_participant(self, p):
        self.participants.append(p)
        print("Registrated Successfully")

    def display_registrations(self):
        print("\n--- All Registrations ---")
        for p in self.participants:
            print(p)

e = Event()

n = int(input("Enter number of participants: "))

for i in range(n):
    print("\nEnter Participant Details:")
    name = input("Enter Name: ")
    reg_no = input("Enter Registration Number: ")
    reg_fees = int(input("Enter Registration Fees: "))

    p = Participant(name, reg_no, reg_fees)
    e.add_participant(p)

e.display_registrations()
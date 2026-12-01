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
        return (f"Name: {self.name}, "
                f"Reg No: {self.reg_no}, "
                f"Fees: {self.reg_fees}, "
                f"Category: {self.category}")


class Event:
    def __init__(self):
        self.participants = []

    def add_participant(self, p):
        self.participants.append(p)
        print("Registed Successfully")

    def display_registrations(self):
        print("\n--- All Event Registrations ---")
        for p in self.participants:
            print(p)

e = Event()

p1 = Participant("Rahul", 101, 6000)
p2 = Participant("Amit", 102, 3000)
p3 = Participant("Priya", 103, 7000)

e.add_participant(p1)
e.add_participant(p2)
e.add_participant(p3)

e.display_registrations()
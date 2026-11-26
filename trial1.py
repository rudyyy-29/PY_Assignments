class Resident:
    def __init__(self, name, flat_no, fee, status):
        self.name = name
        self.flat_no = flat_no
        self.fee = fee
        self.status = status

    def display_details(self):
        print("\n--- Resident Details ---")
        print("Resident Name:", self.name)
        print("Flat Number:", self.flat_no)
        print("Maintenance Fee:", self.fee)
        print("Payment Status:", self.status)


class Society:
    def __init__(self):
        self.residents = []

    def add_resident(self, resident):
        self.residents.append(resident)
        print("\nResident added successfully!")

    def display_all_records(self):
        print("\n===== APARTMENT MAINTENANCE RECORDS =====")

        if len(self.residents) == 0:
            print("No records found.")
        else:
            for resident in self.residents:
                resident.display_details()


# Main Program
society = Society()

while True:
    print("\n===== APARTMENT MANAGEMENT SYSTEM =====")
    print("1. Add Resident")
    print("2. Display All Records")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter Resident Name: ")
        flat_no = input("Enter Flat Number: ")
        fee = float(input("Enter Maintenance Fee: "))

        print("\nPayment Status:")
        print("1. Paid")
        print("2. Pending")

        status_choice = int(input("Enter choice: "))

        if status_choice == 1:
            status = "Paid"
        elif status_choice == 2:
            status = "Pending"
        else:
            print("Invalid status!")
            continue

        resident = Resident(name, flat_no, fee, status)
        society.add_resident(resident)

    elif choice == 2:
        society.display_all_records()

    elif choice == 3:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
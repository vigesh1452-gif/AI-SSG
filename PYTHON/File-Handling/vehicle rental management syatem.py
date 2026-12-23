vehicles = r"C:\Users\alexa\OneDrive\Documents\python\Vehicles.txt"
rentals = r"C:\Users\alexa\OneDrive\Documents\python\rentals.txt"
customers = r"C:\Users\alexa\OneDrive\Documents\python\customer.txt"
def add_vehicle():
    vid = input("Vehicle ID: ").strip()
    typ = input("Vehicle type (Car/Bike): ").strip()
    model = input("Model: ").strip()
    reg = input("Registration number: ").strip()
    rate = input("Rate per day: ").strip()

    with open(vehicles, "a+") as f:
        f.seek(0)
        for line in f:
            v = line.strip().split("|")
            if v[0] == vid or v[3] == reg:
                print("Vehicle already exists!")
                return

        f.write(f"{vid}|{typ}|{model}|{reg}|{rate}|AVAILABLE\n")

    print("Vehicle added successfully!")


def write_customer():
    cid = input("Customer ID: ").strip()
    name = input("Name: ").strip()
    mobile = input("Mobile number: ").strip()

    if len(mobile) != 10 or not mobile.isdigit():
        print("Invalid mobile number!")
        return

    with open(customers, "a+") as f:
        f.seek(0)
        for line in f:
            c = line.strip().split("|")
            if c[0] == cid:
                print("Customer ID already exists!")
                return

        f.write(f"{cid}|{name}|{mobile}\n")

    print("Customer registered successfully!")


def view_vehicles():
    try:
        with open(vehicles, "r") as f:
            data = f.readlines()

            if not data:
                print("No vehicles found!")
                return

            for line in data:
                print(line.strip())

    except FileNotFoundError:
        print("No vehicles found!")


def rent_vehicle():
    cid = input("Customer ID: ").strip()
    vid = input("Vehicle ID: ").strip()
    start = input("Start date (DD-MM-YYYY): ").strip()
    days = int(input("Number of days: "))

    try:
        with open(vehicles, "r") as f:
            data = f.readlines()

        found = False
        rate = 0

        with open(vehicles, "w") as f:
            for line in data:
                v = line.strip().split("|")

                if len(v) == 6 and v[0] == vid and v[5] == "AVAILABLE":
                    v[5] = "RENTED"
                    found = True
                    rate = int(v[4])

                f.write("|".join(v) + "\n")

        if found:
            amount = rate * days
            due = input("Due date (DD-MM-YYYY): ")

            with open(rentals, "a") as f:
                f.write(f"{cid}|{vid}|{start}|{due}|-|{amount}\n")

            print("Rental created successfully!")
            print("Total amount:", amount)

        else:
            print("Vehicle not available or ID not found!")

    except FileNotFoundError:
        print("Vehicle file not found!")


def return_vehicle():
    vid = input("Vehicle ID: ").strip()
    return_date = input("Return date (DD-MM-YYYY): ").strip()
    late_days = int(input("Late days: "))

    try:
        with open(vehicles, "r") as f:
            v_data = f.readlines()

        with open(rentals, "r") as f:
            r_data = f.readlines()

        updated = False

        with open(rentals, "w") as f:
            for line in r_data:
                r = line.strip().split("|")

                if len(r) == 6 and r[1] == vid and r[4] == "-":
                    r[4] = return_date
                    r[5] = str(int(r[5]) + late_days * 150)
                    print("Late charge:", late_days * 150)
                    print("Total amount:", r[5])
                    updated = True

                f.write("|".join(r) + "\n")

        if updated:
            with open(vehicles, "w") as f:
                for line in v_data:
                    v = line.strip().split("|")
                    if len(v) == 6 and v[0] == vid:
                        v[5] = "AVAILABLE"
                    f.write("|".join(v) + "\n")

            print("Vehicle returned successfully!")

        else:
            print("No active rental found!")

    except FileNotFoundError:
        print("Required files not found!")


def rental_history():
    cid = input("Customer ID: ").strip()

    try:
        with open(rentals, "r") as f:
            found = False

            for line in f:
                r = line.strip().split("|")

                if r[0] == cid:
                    print(line.strip())
                    found = True

            if not found:
                print("No rental history found!")
    except FileNotFoundError:
        print("No rental records exist yet!")
while True:
    print("\n--- VEHICLE RENTAL MENU ---")
    print("1. Add Vehicle")
    print("2. Register Customer")
    print("3. View Vehicles")
    print("4. Rent Vehicle")
    print("5. Return Vehicle")
    print("6. Rental History")
    print("0. Exit")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        add_vehicle()

    elif choice == "2":
        write_customer()

    elif choice == "3":
        view_vehicles()

    elif choice == "4":
        rent_vehicle()

    elif choice == "5":
        return_vehicle()

    elif choice == "6":
        rental_history()

    elif choice == "0":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

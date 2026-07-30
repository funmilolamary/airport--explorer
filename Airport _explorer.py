print("========================================")
print("✈️ Welcome to Airport Explorer")
print("Explore airports in Nigeria and South Korea")
print("========================================")

running = True

while running:
    print("\n=== Airport Explorer ===")
    print("1. Nigeria")
    print("2. South Korea")
    print("3. Exit")

    choice = input("Choose a country (1-3): ")

    if choice == "1":
        print("\nAirports in Nigeria")
        print("1. Murtala Muhammed International Airport (LOS) - Lagos")
        print("2. Nnamdi Azikiwe International Airport (ABV) - Abuja")
        print("3. Mallam Aminu Kano International Airport (KAN) - Kano")

        airport = input("Choose an airport (1-3): ")

        if airport == "1":
            print("\nAirport: Murtala Muhammed International Airport")
            print("City: Lagos")
            print("IATA Code: LOS")
            print("Country: Nigeria")

        elif airport == "2":
            print("\nAirport: Nnamdi Azikiwe International Airport")
            print("City: Abuja")
            print("IATA Code: ABV")
            print("Country: Nigeria")

        elif airport == "3":
            print("\nAirport: Mallam Aminu Kano International Airport")
            print("City: Kano")
            print("IATA Code: KAN")
            print("Country: Nigeria")

        else:
            print("Invalid airport choice.")

    elif choice == "2":
        print("\nAirports in South Korea")
        print("1. Incheon International Airport (ICN) - Incheon")
        print("2. Gimpo International Airport (GMP) - Seoul")
        print("3. Jeju International Airport (CJU) - Jeju")
        print("4. Gimhae International Airport (PUS) - Busan")

        airport = input("Choose an airport (1-4): ")

        if airport == "1":
            print("\nAirport: Incheon International Airport")
            print("City: Incheon")
            print("IATA Code: ICN")
            print("Country: South Korea")

        elif airport == "2":
            print("\nAirport: Gimpo International Airport")
            print("City: Seoul")
            print("IATA Code: GMP")
            print("Country: South Korea")

        elif airport == "3":
            print("\nAirport: Jeju International Airport")
            print("City: Jeju")
            print("IATA Code: CJU")
            print("Country: South Korea")

        elif airport == "4":
            print("\nAirport: Gimhae International Airport")
            print("City: Busan")
            print("IATA Code: PUS")
            print("Country: South Korea")

        else:
            print("Invalid airport choice.")

    elif choice == "3":
        print("Thank you for using Airport Explorer. Goodbye!")
        running = False

    else:
        print("Invalid choice. Please choose 1, 2, or 3.")
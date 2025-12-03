################### TOPIC -: Leap year batch checker ###################
#### MADE BY - Jasmeen kaur(72510182) and Aishveer singh sidhu(72510212)

while True:
    print("\n=== LEAP YEAR BATCH CHECKER ===")

    years = input("Enter years separated by space: ")

    # split input into words
    year_list = years.split()

    print("\n--- RESULTS ---")
    for y in year_list:
        # check if input is a number
        if y.isdigit():
            year = int(y)

            # leap year conditions
            if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
                print(year, "is a Leap Year")
            else:
                print(year, "is NOT a Leap Year")
        else:
            print(y, "is not a valid year")

    print("------------------------")

    again = input("Do you want to check again? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you for using the program!")
        break



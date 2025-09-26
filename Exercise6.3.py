# function to convert gallons to liters
def gallons_to_liters(gallons):
    return gallons * 3.78541

# main program (loop until negative value)
while True:
    gallons = float(input("Enter volume in gallons (negative number to quit): "))
    if gallons < 0:
        print("Goodbye!")
        break
    liters = gallons_to_liters(gallons)
    print(f"{gallons} gallons is {liters:.2f} liters")

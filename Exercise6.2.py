import random

# function to roll a dice with given number of sides
def roll_dice(sides):
    return random.randint(1, sides)

# main program
sides = int(input("Enter the number of sides on the dice: "))

result = 0
while result != sides:
    result = roll_dice(sides)
    print("Rolled:", result)

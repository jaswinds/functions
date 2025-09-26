# function to remove odd numbers from a list
def remove_odds(numbers):
    even_numbers = []
    for num in numbers:
        if num % 2 == 0:  # keep only even numbers
            even_numbers.append(num)
    return even_numbers

# main program
original_list = [1, 2, 3, 4, 5, 6, 7, 8]
cut_down_list = remove_odds(original_list)

print("Original list:", original_list)
print("List with odd numbers removed:", cut_down_list)

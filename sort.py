# Taking numbers from user

numbers = input("Enter numbers separated by spaces: ")

# Convert input string into list
num_list = list(map(int, numbers.split()))

# Sort numbers
num_list.sort()

# Display sorted list
print("Sorted numbers are:")

for num in num_list:
    print(num, end=" ")

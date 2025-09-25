# Prompt the user to enter 5 numbers
numbers = []
for i in range(5):
    num = float(input("Enter number " + str(i+1) + ": "))
    numbers.append(num)

# Calculate the average
average = sum(numbers) / len(numbers)

# Print the average
print("The average of the numbers is:", average)

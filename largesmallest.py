numbers = []

n = int(input("Enter how many number you want to add: "))

for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

print("The list of number is:", numbers)

largest = max(numbers)
smallest = min(numbers)

print("Largest number in the list:", largest)
print("Smallest number in the list:", smallest)








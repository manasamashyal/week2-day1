numbers = []

n = int(input("Enter how many numbers you want in the list: "))

for i in range(n):
    num = int(input(f"Enter number {i + 1}:"))
    numbers.append(num)

print("Original list:", numbers)

ascending = sorted(numbers)
print("List in ascending order:", ascending)

descending = sorted(numbers, reverse=True)
print("List is descending order:", descending)


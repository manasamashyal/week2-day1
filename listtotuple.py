my_list = []

n = int(input("Enter how many elements you want in the list: "))

for i in range(n):
    element = input(f"Enter element {i+1}: ")
    my_list.append(element)

print("List:", my_list)

my_tuple = tuple(my_list)

print("Tuple:", my_tuple)



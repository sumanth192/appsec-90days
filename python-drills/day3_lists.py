"""numbers = [1, 2, 3, 4, 5]                   # 1. Make a list of 5 numbers

while True:                                 # 2. Keep repeating forever (until we say stop)
    index = int(input("Index: "))           # 3. Ask which spot in the list to change

    if index == -6:                         # 4. If the user types -1...
        break                               #    ...stop the loop and end the program

    new_value = int(input("New value: "))   # 5. Ask for the new number
    numbers[index] = new_value              # 6. Put the new number into that spot
    print(numbers)                          # 7. Show the updated list

    
numbers = []
shoe_sizes = []

numbers.append(5)
numbers.append(10)
numbers.append(3)

shoe_sizes.append(37)
shoe_sizes.append(44)
shoe_sizes.append(40)
shoe_sizes.append(28)

print("Numbers:" + str(numbers))
print("Shoe sizes:" + str(shoe_sizes))


items = []                              # 1. Start with an empty list
count = int(input("How many items: "))  # 2. Ask how many numbers to add

i = 1                                   # 3. Start counting from 1
while i <= count:                       # 4. Repeat until we reach that count
    value = int(input(f"Item {i}: "))   # 5. Ask for the next number
    items.append(value)                 # 6. Add it to the end of the list
    i += 1                              # 7. Increase the counter by 1

print(items)                            # 8. Print the finished lists
"""
a = 5
b = 6
print(a+b)
print(a+b)
"""xyz
xyz
arati singhs"""
dictionaruy = {
    'a': 1,
    'b': 2,
    'c': 3
}
tuple_data = (10, 20, 30, 40, 50)
list = [100, 200, 300, 400, 500]

# For loop through dictionary
for key, value in dictionaruy.items():
    print(f"Key: {key}, Value: {value}")

# For loop through tuple
for item in tuple_data:
    print(f"Tuple Item: {item}")

# For loop through list
for element in list:
    print(f"List Element: {element}")


# For in loop with range
for i in range(5):
    print(f"Range Value: {i}")

# For 4 sampe 7
for i in range(4, 8):
    print(f"Single Value Range: {i}")

# While loop
count = 0
while count < 5:
    print(f"While Count: {count}")
    count += 1

# Nested loops
for i in range(3):
    for j in range(2):
        print(f"Nested Loop i: {i}, j: {j}")
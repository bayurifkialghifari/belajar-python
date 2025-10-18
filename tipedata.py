string = "GGWP"
integer = 42
floating_point = 3.14
boolean = True
list_data = [1, 2, 3, 4, 5] # Bisa diubah (Mutable)
tuple_data = (10, 20, 30) # Gak bisa diubah (Immutable)
set_data = {100, 200, 300}
dictionary_data = {"name": "Alice", "age": 30, "city": "New York"}
none_type = None

print("String:", string)
print("Integer:", integer)
print("Floating Point:", floating_point)
print("Boolean:", boolean)
print("List:", list_data)
print("List First Element:", list_data[0])
print("Tuple:", tuple_data)
print("Tuple First Element:", tuple_data[0])
print("Set:", set_data)
print("Set contains 200:", 200 in set_data)
print("Dictionary:", dictionary_data)
print("Dictionary Name:", dictionary_data["name"])
print("Dictionary Keys:", list(dictionary_data.keys()))
print("Dictionary Values:", list(dictionary_data.values()))
print("None Type:", none_type)
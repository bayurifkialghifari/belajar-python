import math

float=3.14
string="True"

print("Float value is: ", float)
print("Float value is: ", str(float))
print("Integer value is: ", int(float))

# Round up
print("Rounded value is: ", math.ceil(float))

# Round down
print("Rounded value is: ", math.floor(float))

# Convert string to boolean
print("String value is: ", string == True)
print("String value to boolean is: ", bool(string) == True)

# Get type
print("Type of float variable: ", type(float))
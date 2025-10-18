class Test:
    def __init__(self, value):
        self.value = value

    def display(self):
        print(f"Value: {self.value}")

    def set_value(self, new_value):
        self.value = new_value

    def get_value(self):
        return self.value

test = Test(10)
test.display()
test.set_value(20)
print(test.get_value())
class Class:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}!"

    def get_name(self):
        return self.name

    def set_name(self, new_name):
        self.name = new_name

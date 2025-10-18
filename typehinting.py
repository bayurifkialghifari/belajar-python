name: str = "Alice"
age: int = 30
height: float = 5.7
is_student: bool = False

def greet(name: str) -> str:
    return f"Hello, {name}!"
def get_student_grades() -> dict[str, list[int]]:
    return {
        "Alice": [90, 85, 88],
        "Bob": [78, 82, 80]
    }
def find_user(username: str) -> dict[str, str]:
    users = {
        "alice": {"name": "Alice", "age": "30"},
        "bob": {"name": "Bob", "age": "25"}
    }
    return users.get(username)

def non_typed_function(param) -> None:
    print(f"Parameter yang diterima: {param}")

# Custom type
from typing import Union

def process_value(value: Union[int, str]) -> str:
    if isinstance(value, int):
        return f"Nilai integer: {value}"
    elif isinstance(value, str):
        return f"Nilai string: {value}"
    else:
        return "Tipe data tidak dikenali"

print(greet(name))
print(get_student_grades())
print(find_user("alice"))
print(find_user("bob"))
print(non_typed_function(42))
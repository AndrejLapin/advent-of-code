from pathlib import Path
from functools import partial
# from typing import callable

TEST_INPUT = "test-input.txt"
ACTUAL_INPUT = "input.txt"
script_dir = Path(__file__).resolve().parent


def set_number(set_val: str, number: int) -> int:
    if number == 0:
        return int(set_val)
    string_num = str(number)
    string_num += set_val
    if len(string_num) > 4:
        return number
    return int(string_num)


def multiply(val: int, number: int) -> int:
    result = number * val
    if result >= pow(10, 4):
        return number
    return result


def divide(val: int, number: int) -> int:
    result = number // val
    if result >= pow(10, 4):
        return number
    return result


def replace(a: str, b: str, number: int) -> int:
    result = str(number).replace(a, b)
    return int(result)


def octal(number: int) -> int:
    octal_number = 0
    digit = 0
    while number > 0:
        octal_number += number % 8 * pow(10, digit)
        digit += 1
        number //= 8
    if octal_number >= pow(10, 4):
        return number
    return octal_number


def bksp(number: int) -> int:
    # print("[bksp] ", end="")
    string_num = str(number)
    string_num = string_num[:-1]
    if len(string_num) <= 0:
        return 0
    return int(string_num)


first_instructions: list[callable] = []
any_instructions: list[callable] = []
with open(script_dir/ACTUAL_INPUT, "r") as file:
    buttons = file.read().split(" ")
    for button in buttons:
        if "*" in button:
            index = button.find("*")
            number = int(button[index + 1: index + 2])
            any_instructions.append(partial(multiply, number))
        elif "/" in button:
            index = button.find("/")
            number = int(button[index + 1: index + 2])
            any_instructions.append(partial(divide, number))
        elif "->" in button:
            index = button.find("->")
            a = button[1:index]
            b = button[index + 2: index + 3]
            any_instructions.append(partial(replace, a, b))
            if a == '0':
                first_instructions.append(partial(replace, a, b))
        elif "oct" in button:
            any_instructions.append(octal)
        elif "bksp" in button:
            any_instructions.append(bksp)
        else:
            number = button[1:2]
            first_instructions.append(partial(set_number, number))
            any_instructions.append(partial(set_number, number))


all_numbers: set[int] = set()
new_numbers: set[int] = set()
to_add_numbers: set[int] = set()
for button in first_instructions:
    new_numbers.add(button(0))

while len(new_numbers) > 0:
    for number in new_numbers:
        for button in any_instructions:
            new_number = button(number)
            if new_number not in all_numbers and new_number not in new_numbers:
                to_add_numbers.add(button(number))
    all_numbers |= new_numbers
    new_numbers = to_add_numbers
    to_add_numbers = set()

result = 0
for number in all_numbers:
    result += number
print(result)

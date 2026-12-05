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
    return int(string_num)


def multiply(val: int, number: int) -> int:
    return number * val


def divide(val: int, number: int) -> int:
    # print(f"[/{val}] ", end="")
    return number // val


def replace(a: str, b: str, number: int) -> int:
    # print(f"[{a}->{b}] ", end="")
    result = str(number).replace(a, b)
    return int(result)


def octal(number: int) -> int:
    # print("[oct] ", end="")
    octal_number = 0
    digit = 0
    while number > 0:
        octal_number += number % 8 * pow(10, digit)
        digit += 1
        number //= 8
    return octal_number


def bksp(number: int) -> int:
    # print("[bksp] ", end="")
    string_num = str(number)
    string_num = string_num[:-1]
    if len(string_num) <= 0:
        return 0
    return int(string_num)


numbers: set[int] = set()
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

BUTTON_COUNT = len(any_instructions)
# first indeces have to be for one button
COMBINATION_COUNT = len(first_instructions) *\
    BUTTON_COUNT * (BUTTON_COUNT + 1) + len(first_instructions)
print(COMBINATION_COUNT)
for combination in range(COMBINATION_COUNT):
    # what to do with combination
    number = 0
    leftover = combination
    button_index = leftover % len(first_instructions)
    number = first_instructions[button_index](number)
    if combination >= len(first_instructions):
        leftover -= len(first_instructions)
        leftover //= len(first_instructions)
        button_index = leftover % BUTTON_COUNT
        number = any_instructions[button_index](number)
        button_index = leftover // BUTTON_COUNT
        if button_index < BUTTON_COUNT:
            number = any_instructions[button_index](number)
    # print(number)
    numbers.add(number)

result = 0
for number in numbers:
    result += number
print(result)

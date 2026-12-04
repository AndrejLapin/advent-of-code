from pathlib import Path

TEST_INPUT = "wronged-inputs.txt"
ACTUAL_INPUT = "input.txt"
script_dir = Path(__file__).resolve().parent

def instruction_fits(instruction, barcode) -> bool:
    for index, char in enumerate(barcode):
        if char == '?':
            continue
        instruction_char = instruction[index % len(instruction)]

        if instruction_char == '?':
            walk_back = index - len(instruction)
            walk_back_char = '?'
            while walk_back > 0 and walk_back_char == '?':
                walk_back_char = barcode[walk_back]
                walk_back -= len(instruction)
            if walk_back_char != '?' and char != walk_back_char:
                return False
        else:
            if char != instruction_char:
                return False
    return True


instructions_count = 0
with open(script_dir/ACTUAL_INPUT, "r") as file:
    for barcode in file:
        barcode = barcode.strip()
        instruction_length = max(1, len(set(barcode) - {'?'}))
        while instruction_length < len(barcode):
            instruction = barcode[0:instruction_length]
            if instruction_fits(instruction, barcode):
                break
            instruction_length += 1
        instructions_count += instruction_length
print(instructions_count)

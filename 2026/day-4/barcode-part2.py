from pathlib import Path

TEST_INPUT = "big-code.txt"
ACTUAL_INPUT = "input.txt"
script_dir = Path(__file__).resolve().parent

# probably because the barcode is so long in part 2, the ednge case where walkback is to symbol '?'
# and no propper check is done whether this symbol fits the space is never encountered
def instruction_fits(instruction, barcode) -> bool:
    for index, char in enumerate(barcode):
        if char == '?':
            continue
        instruction_char = instruction[index % len(instruction)]

        if instruction_char == '?':
            walk_back = index - len(instruction)
            if walk_back > 0 and barcode[walk_back] != '?' and char != barcode[walk_back]:
                return False
        else:
            if char != instruction_char:
                return False
    return True


instructions_count = 0
with open(script_dir/ACTUAL_INPUT, "r") as file:
    barcode = "".join(file.read().splitlines())
    instruction_length = 1
    while instruction_length < len(barcode):
        instruction = barcode[0:instruction_length]
        if instruction_fits(instruction, barcode):
            break
        instruction_length += 1
    instructions_count += instruction_length
print(instructions_count)

from pathlib import Path

TEST_INPUT = "test-input.txt"
ACTUAL_INPUT = "input.txt"
script_dir = Path(__file__).resolve().parent

def instruction_fits(instruction, barcode) -> bool:
    for index, char in enumerate(barcode):
        if char == '?':
            continue
        if char != instruction[index % len(instruction)]:
            return False
    return True


instructions_count = 0
with open(script_dir/ACTUAL_INPUT, "r") as file:
    for barcode in file:
        barcode = barcode.strip()
        # print("============================")
        # print(barcode)
        instruction_length = 1
        if '?' in barcode:
            unique_chars = set(barcode)
            unique_chars.remove('?')
            unique_chars = list(unique_chars)
            while instruction_length < len(barcode) and len(unique_chars) > 1:
                initial_snippet = barcode[0:instruction_length]

                indices = [i for i, char in enumerate(initial_snippet) if char == '?']
                fitting_found = False
                # print(f"Instruction length - {instruction_length}, unique characters - {len(unique_chars)}, spaces count - {initial_snippet.count('?')}, combos - {pow(len(unique_chars), initial_snippet.count('?'))}")
                for combination in range(pow(len(unique_chars), initial_snippet.count('?'))):
                    leftover = combination
                    instruction = list(initial_snippet)
                    for index in range(initial_snippet.count('?') -1, -1, -1):
                        divisor = pow(len(unique_chars), index)
                        char_index = leftover // divisor
                        leftover = leftover % divisor
                        instruction[indices[index]] = unique_chars[char_index]

                    # print(f"{combination}:{instruction}")
                    if instruction_fits(instruction, barcode):
                        fitting_found = True
                        break
                if fitting_found:
                    break
                instruction_length += 1
        else:
            while instruction_length < len(barcode):
                instruction = barcode[0:instruction_length]
                if instruction_fits(instruction, barcode):
                    break
                instruction_length += 1
        # print(instruction_length)
        instructions_count += instruction_length
print(instructions_count)

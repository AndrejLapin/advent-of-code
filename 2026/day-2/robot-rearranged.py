from pathlib import Path

TEST_INPUT = "test-input.txt"
ACTUAL_INPUT = "input.txt"
script_dir = Path(__file__).resolve().parent

# pattern -> roygbv...

WAYPOINT_OFFSETS: dict[str, int] = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

instructions: dict[str, int] = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0
}

traveled_spaces: int = 0
current_space = 'r'
with open(script_dir/ACTUAL_INPUT, "r") as file:
    while char := file.read(1):
        instructions[char] = instructions[char] + 1

instructions_left = True
furthest_instruction = current_space
furthest_instruction_count = instructions[furthest_instruction]
while instructions_left:
    while furthest_instruction_count != 0:
        current_offset = WAYPOINT_OFFSETS[current_space]
        offset = WAYPOINT_OFFSETS[furthest_instruction]
        diff = offset - current_offset
        if diff <= 0:
            diff += 6
        traveled_spaces += diff
        current_space = furthest_instruction
        instructions[furthest_instruction] = instructions[furthest_instruction] - 1
        furthest_instruction_count = instructions[furthest_instruction]
    instruction_keys = list(instructions.keys())
    current_key_index = instruction_keys.index(furthest_instruction)
    next_key_index = current_key_index - 1
    if next_key_index < 0:
        instructions_found = False
        for key, value in reversed(instructions.items()):
            if value > 0:
                next_key_index = instruction_keys.index(key)
                instructions_found = True
                break
        if not instructions_found:
            instructions_left = False
            break
    furthest_instruction = instruction_keys[next_key_index]
    furthest_instruction_count = instructions[furthest_instruction]

print(traveled_spaces)
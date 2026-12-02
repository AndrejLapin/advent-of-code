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

traveled_spaces: int = 0
current_space = "r"
with open(script_dir/ACTUAL_INPUT, "r") as file:
    while char := file.read(1):
        current_offset = WAYPOINT_OFFSETS[current_space]
        offset = WAYPOINT_OFFSETS[char]
        diff = offset - current_offset
        if diff <= 0:
            diff += 6
        traveled_spaces += diff
        current_space = char

print(traveled_spaces)
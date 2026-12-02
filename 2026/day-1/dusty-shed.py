from pathlib import Path

LEAST = True
TEST_INPUT = "test-input.txt"
ACTUAL_INPUT = "input.txt"
script_dir = Path(__file__).resolve().parent


repeated_ids: [int, int] = {}
# highest_ids: [int, str] = {}
with open(script_dir/ACTUAL_INPUT, "r") as file:
    for line in file:
        number = int(line)
        # print(line, end="")
        current_repeats = 0
        if number in repeated_ids:
            current_repeats = repeated_ids[number] + 1
            repeated_ids[number] = current_repeats
        else:
            current_repeats = 1
            repeated_ids[number] = current_repeats
# print(repeated_ids)
sorted_dict = dict(sorted(repeated_ids.items(), key=lambda item: item[1], reverse = not LEAST))
first_keys = list(sorted_dict.keys())[:3]
result = 1
for key in first_keys:
    result *= key
print(result)
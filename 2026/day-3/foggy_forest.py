from pathlib import Path

TEST_INPUT = "test-input.txt"
ACTUAL_INPUT = "input.txt"
script_dir = Path(__file__).resolve().parent

TREE_CHAR = '#'
forest: list[str] = []
square_count = 0
with open(script_dir/ACTUAL_INPUT, "r") as file:
    line_index = 0
    for line in file:
        forest.append(line)
# print(forest)
for line_index, forest_line in enumerate(forest):
    for index, char in enumerate(forest_line):
        if char == TREE_CHAR:
            # print(f"Tree at {line_index}:{index}")
            # start checking for trees forming the square
            reduced_line = forest_line[index+1:]
            if len(reduced_line) < 1:
                continue
            for right_index, top_right_char in enumerate(reduced_line):
                right_index += index + 1
                if top_right_char == TREE_CHAR:
                    width = right_index - index
                    # print(f"Width tree at {line_index}:{right_index} with width {width}")
                    if width + line_index >= len(forest):
                        break
                    if forest[width + line_index][index] == TREE_CHAR \
                    and forest[width + line_index][right_index] == TREE_CHAR:
                        square_count += 1

    # print(forest_line)
print(square_count)
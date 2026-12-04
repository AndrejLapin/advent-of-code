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
            reduced_lines = forest[:line_index+1]
            for inner_line_index, inner_line in enumerate(reduced_lines):
                reduced_line = inner_line[index+1:]
                if len(reduced_line) < 1:
                    continue
                for right_index, top_right_char in enumerate(reduced_line):
                    right_index += index + 1
                    if top_right_char == TREE_CHAR:
                        direction_y = inner_line_index - line_index
                        direction_x = right_index - index
                        rotated_y = direction_x * -1
                        rotated_x = direction_y

                        bottom_left_y = line_index + rotated_y
                        bottom_left_x = index + rotated_x
                        bottom_right_y = bottom_left_y + direction_y
                        bottom_right_x = bottom_left_x + direction_x

                        if bottom_left_y < 0 or bottom_right_y < 0 or\
                            bottom_left_x < 0 or bottom_right_x < 0:
                            continue

                        if bottom_left_y >= len(forest) or bottom_right_y >= len(forest)\
                            or bottom_left_x >= len(forest_line) or bottom_right_x >= len(forest_line):
                            continue

                        if forest[bottom_left_y][bottom_left_x] == TREE_CHAR and\
                            forest[bottom_right_y][bottom_right_x] == TREE_CHAR:
                            # print("====================")
                            # print(f"{line_index}:{index} - {inner_line_index}:{right_index}")
                            # print(f"{bottom_left_y}:{bottom_left_x} - {bottom_right_y}:{bottom_right_x}")
                            # print("====================")
                            square_count += 1
    # print(forest_line)
print(square_count)
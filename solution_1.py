# The map is a grid where each position either contains a tree (#)
# or just ground (.). Your job is to count the number of times that
# four trees occur exactly at the four corners of a grid-aligned square.
# Analyze your map of all the trees in the area. How many squares does the map contain?


def solution_part_one(
    tree_map_file: str, tree: str = "#", ground: str = "."
) -> int:
    res = 0
    tree_map = []
    with open(tree_map_file, "r") as f:
        for line in f:
            tree_map.append(list(line.strip(" \n")))
    for line_i in range(len(tree_map)):
        line = tree_map[line_i]
        left, right = 0, 0
        while left != len(line) - 1:
            while tree in line[right + 1 :] and line[left] == tree:
                right = line.index(tree, right + 1)
                search_line_i = right - left + line_i
                if (
                    search_line_i < len(tree_map)
                    and tree_map[search_line_i][left] == tree
                    and tree_map[search_line_i][right] == tree
                ):
                    res += 1
            left += 1
            right = left
    return res


print(solution_part_one("input.txt"))


def solution_part_two(
    tree_map_file: str, tree: str = "#", ground: str = "."
) -> int:
    res = 0

    return res


print(solution_part_two("input.txt"))

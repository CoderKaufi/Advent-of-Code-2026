pattern = "roygbv"


def solution_part_one(pattern: str, program_file: str) -> int:
    res = 0
    cur = pattern[0]
    with open(program_file, "r") as file:
        for program in file:
            program.strip(" \n")
            program = list(program)
        for wp in program:
            cur_i = pattern.index(cur)
            wp_i = (pattern * 2).index(wp, cur_i + 1)
            res += wp_i - cur_i
            cur = wp
    return res


print(solution_part_one(pattern, "input.txt"))


def solution_part_two(pattern: str, program_file: str) -> int:
    res = 0
    cur = pattern[0]
    furthest = pattern[0]
    distance = 1
    with open(program_file, "r") as file:
        for program in file:
            program.strip(" \n")
            program = list(program)
        while program:
            cur_i = pattern.index(cur)
            furthest_i = (pattern * 2).index(furthest, cur_i + 1)
            if furthest in program:
                program.remove(furthest)
                res += furthest_i - cur_i
                cur = furthest
            else:
                while pattern[furthest_i - cur_i - distance] not in program:
                    distance += 1
                furthest = pattern[furthest_i - cur_i - distance]
                distance = 1
    return res


print(solution_part_two(pattern, "input.txt"))

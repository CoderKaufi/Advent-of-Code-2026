# The robot has a program (your puzzle input) which tells it which color of waypoint
# to go to next. The robot always goes to the very next waypoint of the indicated color.
# So, if the robot were at a red waypoint, an instruction of o would cause it to
# travel a distance of 1 (to the waypoint directly in front of it),
# while an instruction of r would cause it to travel a distance of 6 before it found
# the next red waypoint.
# Starting at a red waypoint, what distance would the program cause the robot to travel?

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

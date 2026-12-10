from collections import defaultdict
from collections import OrderedDict
from collections import Counter


def solution_part_one(text_file_name: str, topX: int = 3) -> int:
    value_frequencies = defaultdict(int)
    res = 1
    with open(text_file_name, "r") as input:
        for i in input:
            i = int(i.strip("\n "))
            value_frequencies[i] += 1
        value_frequencies = OrderedDict(
            sorted(
                value_frequencies.items(),
                key=lambda item: item[1],
                reverse=True,
            )[:topX]
        )
        for v in value_frequencies.keys():
            res *= v
        return res


print(solution_part_one("input.txt"))


def solution_part_two(textFileName: str, bottomX: int = 3) -> int:
    value_frequencies = defaultdict(int)
    res = 1
    with open(textFileName, "r") as input:
        for i in input:
            i = int(i.strip("\n "))
            value_frequencies[i] += 1
        value_frequencies = OrderedDict(
            sorted(value_frequencies.items(), key=lambda item: item[1])[
                :bottomX
            ]
        )
        for v in value_frequencies.keys():
            res *= v
        return res


print(solution_part_two("input.txt"))


def solution_part_one_counter(text_file_name: str, topX: int = 3) -> int:
    values = []
    res = 1
    with open(
        text_file_name,
        "r",
    ) as input:
        for i in input:
            i = int(i.strip("\n "))
            values.append(i)
    ctr = Counter(values)
    for v in ctr.most_common()[:topX]:
        res *= v[0]
    return res


print(solution_part_one_counter("input.txt"))


def solution_part_two_counter(text_file_name: str, bottomX: int = 3) -> int:
    values = []
    res = 1
    with open(
        text_file_name,
        "r",
    ) as input:
        for i in input:
            i = int(i.strip("\n "))
            values.append(i)
    ctr = Counter(values)
    for v in ctr.most_common()[-bottomX:]:
        res *= v[0]
    return res


print(solution_part_two_counter("input.txt"))

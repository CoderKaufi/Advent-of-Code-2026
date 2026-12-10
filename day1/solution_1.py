from collections import OrderedDict


def solutionPartOne(text_file_name: str, topX: int = 3) -> int:
    value_frequencies = {}
    res = 1
    with open(text_file_name, "r") as input:
        for i in input:
            i = int(i.strip("\n "))
            value_frequencies[i] = value_frequencies.get(i, 0) + 1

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


print(solutionPartOne("input.txt"))

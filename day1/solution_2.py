# Zadání: dostal jsem seznam čísel (input.txt) v tomto seznamu se čísla opakují
# musím najít tři nejvíce zastoupená čísla a vrátit jejich součin
from collections import defaultdict
def solutionPartOne(textFileName : str, topX : int = 3):
    countOf = defaultdict(int)
    topDict = {}
    res = 1
    with open(textFileName, 'r') as input:
        for i in input:
            countOf[i] += 1
            if len(topDict) < topX:
                topDict[int(i)] = countOf[i]
            elif countOf[i] > min(topDict.values()):
                topDict[int(i)] = countOf[i]
                for e in topDict:
                    if topDict[e] == min(topDict.values()):
                        topDict.pop(e)
                        break
        for v in topDict.keys(): res *= v
        return res
print(solutionPartOne('input.txt'))

# part2: nejméně zastoupená čísla a vrátit jejich součin
def solutionPartTwo(textFileName : str, bottomX : int = 3):
    countOf = defaultdict(int)
    bottomDict = {}
    res = 1
    with open(textFileName, 'r') as input:
        for i in input:
            countOf[i] += 1

        for i in countOf:
            if len(bottomDict) < bottomX:
                bottomDict[int(i)] = countOf[i]
            elif countOf[i] < max(bottomDict.values()):
                bottomDict[int(i)] = countOf[i]
                for e in bottomDict:
                    if bottomDict[e] == max(bottomDict.values()):
                        bottomDict.pop(e)
                        break
        for v in bottomDict.keys(): res *= v
        return res

print(solutionPartTwo('input.txt'))
# 15 minut jsem nemohl přijít na to, proč part 2 nefunguje a zjistil jsem,
# že poslední číslo bylo ze souboru přečteno jako 194 bez \n (narozdíl od všech ostatních),
# a proto to můj kod detekoval jako jedinou instanci, i když je číslo 194 v input.txt pětkrát
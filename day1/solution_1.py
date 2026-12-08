# Zadání: dostal jsem seznam čísel (input.txt) v tomto seznamu se čísla opakují
# musím najít tři nejvíce zastoupená čísla a vrátit jejich součin

def solutionPartOne(textFileName : str, topX : int = 3):
    countOf = {}
    topDict = {}
    res = 1
    with open(textFileName, 'r') as input:
        for i in input:
            if i in countOf.keys():
                countOf[i] += 1
            else:
                countOf[i] = 1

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

# part dva jsem udělal jen v solution 2, kde jsem použil defaultdict z knihovny collections
from itertools import product
def solution(word):
    nlist = []
    for i in range(5):
        for j in product((['A', 'E', 'I', 'O', 'U']), repeat=i+1):
            nlist.append("".join(j))
    nlist.sort()
    return nlist.index(word) + 1
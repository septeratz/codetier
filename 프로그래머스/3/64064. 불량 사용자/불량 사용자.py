import re
from itertools import permutations

def solution(user_id, banned_id):
    banre = [re.compile("^" + i.replace("*", ".") + "$") for i in banned_id]
    match = set()
    for p in permutations(user_id, len(banned_id)):
        is_match = True
        for i in range(len(banned_id)):
            if not banre[i].match(p[i]):
                is_match = False
                break
        
        if is_match:
            match.add(tuple(sorted(p)))
            
    answer = len(match)
    
    return answer 
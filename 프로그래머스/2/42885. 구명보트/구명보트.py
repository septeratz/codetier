def solution(people, limit):
    
    psort = people
    psort.sort()
    
    answer = 0
    left = 0
    right = len(psort) - 1
    
    while left <= right:
        if (psort[left] + psort[right] <= limit):
            left += 1
        right -= 1
        answer += 1
    
    return answer
def solution(n, times):
    times.sort()
    answer = 0
    left = 1
    right = max(times) * n
    total = 0
    while left <= right:
        mid = (left + right) // 2
        total = sum(mid // t for t in times)
        if total >= n:
            answer = mid
            right = mid - 1
        else:
            left = mid + 1
        
        
    return answer
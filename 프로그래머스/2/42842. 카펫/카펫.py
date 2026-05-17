def solution(brown, yellow):
    answer = []
    total = brown + yellow
    for i in range(1, int(total/2) + 1):
        if total % i == 0:
            temp = total / i
            if yellow == (temp - 2) * (i - 2):
                return [temp, i]
    return answer
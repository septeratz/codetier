def solution(n, results):
    mat = [[False] * (n+1) for _ in range(n+1)]
    for win, lose in results:
        mat[win][lose] = True
    
    # a -> b, b -> c면 a -> c
    for i in range(1,n+1):
        for j in range(1,n+1):
            for k in range(1,n+1):
                if mat[j][i] and mat[i][k]: mat[j][k] = True
    # 그 결과 전부 확인
    answer = 0
    for i in range(n+1):
        count = 0
        for j in range(n+1):
            if i == j: continue
            if mat[i][j] or mat[j][i]:
                count += 1
        if count == n-1:
            answer += 1
    
    return answer
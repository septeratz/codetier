def solution(arr):
    answer = [0, 0]
    
    def div(r, c, n):
        first_val = arr[r][c]
        
        # 현재 영역 내부가 모두 같은 숫자인지 확인
        is_same = True
        for i in range(r, r + n):
            for j in range(c, c + n):
                if arr[i][j] != first_val:
                    is_same = False
                    break
            if not is_same:
                break
                
        # 모두 같은 숫자라면 카운트 + 1
        if is_same:
            answer[first_val] += 1
            return
        
        n = n // 2
        div(r, c, n)
        div(r, c + n, n)
        div(r + n, c, n)
        div(r + n, c + n, n)

    div(0, 0, len(arr))
    return answer
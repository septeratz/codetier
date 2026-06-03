from collections import deque

def solution(x, y, n):
    # 시작과 끝이 같다면 0
    if x == y:
        return 0
        
    q = deque([(x, 0)]) # (현재 값, 연산 횟수)
    visited = set([x])  # 중복 방문 방지용 set
    
    while q:
        curr, count = q.popleft()
        
        # 다음 이동할 수 있는 3가지 후보
        for nxt in (curr + n, curr * 2, curr * 3):
            if nxt == y:
                return count + 1
                
            if nxt < y and nxt not in visited:
                visited.add(nxt)
                q.append((nxt, count + 1))
                
    return -1 # 끝내 못 만들었을 때
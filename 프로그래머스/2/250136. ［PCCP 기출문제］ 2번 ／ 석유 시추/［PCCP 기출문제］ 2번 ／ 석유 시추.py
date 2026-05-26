import sys
sys.setrecursionlimit(1000000)

def solution(land):
    n = len(land)     
    m = len(land[0])
    # 각 열의 석유 누적합을 저장할 배열
    result = [0] * m
    
    # 상하좌우 탐색용
    dr = [-1, 0, 1, 0]
    dc = [0, -1, 0, 1]
    
    def dfs(r, c, columns):
        land[r][c] = 0
        columns.add(c) # 현재 열 번호 기록
        
        size = 1 # 현재 칸 크기 1 확보
        for i in range(4):
            nextr, nextc = r + dr[i], c + dc[i]
            if 0 <= nextr < n and 0 <= nextc < m and land[nextr][nextc] == 1:
                size += dfs(nextr, nextc, columns) # 연결된 칸들의 크기를 더함
        return size

    # 맵 전체를 돌며 석유 덩어리 찾기
    for i in range(n):
        for j in range(m):
            if land[i][j] == 1:
                visited_cols = set()
                # 덩어리 총 크기 계산, 이후 그 값을 계속 더함
                # 1회 탐색으로 최대 column 값을 찾기 위함
                cluster_size = dfs(i, j, visited_cols)
                
                for col in visited_cols:
                    result[col] += cluster_size
                    
    return max(result)
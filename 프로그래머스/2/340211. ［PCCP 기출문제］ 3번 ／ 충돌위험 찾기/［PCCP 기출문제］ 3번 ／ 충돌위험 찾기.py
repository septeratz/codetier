from collections import Counter

def solution(points, routes):
    # 위치 찾기
    point_map = {i + 1: (p[0], p[1]) for i, p in enumerate(points)}
    robots = []
    
    # 거쳐가는 곳들 전부 검사
    for i in routes:
        trace = []
        curr, curc = point_map[i[0]]
        trace.append((curr, curc))
        
        # row 먼저 계산, 이후 col 계산
        for j in range(1, len(i)):
            dstr, dstc = point_map[i[j]]
            
            while curr != dstr:
                curr += 1 if curr < dstr else -1
                trace.append((curr, curc))
            while curc != dstc:
                curc += 1 if curc < dstc else -1
                trace.append((curr, curc))
        # 이동 경로 모두 넣음
        robots.append(trace)
    
    answer = 0
    time = 0
    while True:
        curpos = []
        
        # 현재 시간에 살아있는 로봇들의 좌표 수집
        for trace in robots:
            if time < len(trace):
                curpos.append(trace[time])
                
        # 모든 로봇이 운송을 마치고 맵에서 사라졌다면 종료
        if not curpos:
            break
            
        # 좌표별로 몇 대의 로봇이 있는지 카운트
        counts = Counter(curpos)
        for pos, count in counts.items():
            if count >= 2: # 2대 이상 모인 거 전부 체크
                answer += 1
        # 다음 시간으로 이동
        time += 1
    
    return answer
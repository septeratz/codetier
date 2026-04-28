from collections import deque

def solution(bridge_length, weight, truck_weights):
    answer = 0
    bridge = deque([0] * bridge_length) # 다리 길이만큼 0으로 채움
    truck_queue = deque(truck_weights) # 대기 트럭
    curw = 0 # 현재 다리 위 총 무게
    
    while bridge:
        answer += 1
        temp = bridge.popleft()
        curw -= temp
        
        if truck_queue:
            if curw + truck_queue[0] <= weight:
                newt = truck_queue.popleft()
                bridge.append(newt)
                curw += newt
            else:
                bridge.append(0)
                
    return answer
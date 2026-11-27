'''
문제
조규현과 백승환은 터렛에 근무하는 직원이다. 하지만 워낙 존재감이 없어서 인구수는 차지하지 않는다. 
다음은 조규현과 백승환의 사진이다.

이석원은 조규현과 백승환에게 상대편 마린(류재명)의 위치를 계산하라는 명령을 내렸다. 
조규현과 백승환은 각각 자신의 터렛 위치에서 현재 적까지의 거리를 계산했다.

조규현의 좌표 $(x_1, y_1)$와 백승환의 좌표 $(x_2, y_2)$가 주어지고, 
조규현이 계산한 류재명과의 거리 $r_1$과 백승환이 계산한 류재명과의 거리 $r_2$가 주어졌을 때, 
류재명이 있을 수 있는 좌표의 수를 출력하는 프로그램을 작성하시오.

입력
첫째 줄에 테스트 케이스의 개수 $T$가 주어진다. 각 테스트 케이스는 다음과 같이 이루어져 있다.

한 줄에 공백으로 구분 된 여섯 정수 $x_1$, $y_1$, $r_1$, $x_2$, $y_2$, $r_2$가 주어진다.

출력
각 테스트 케이스마다 류재명이 있을 수 있는 위치의 수를 출력한다. 
만약 류재명이 있을 수 있는 위치의 개수가 무한대일 경우에는 -1 출력한다.
'''

import sys
T = int(sys.stdin.readline())
for i in range(T):
    nlist = list(int(x) for x in sys.stdin.readline().split())
    result = -1
    # 중심이 같을 경우
    if nlist[0] == nlist[3] and nlist[1] == nlist[4]:
        if nlist[2] == nlist[5]:
            result = -1
        else:
            result = 0
    # 중심이 다를 경우
    else:
        # 중심 간 거리 계산
        d = ((nlist[0] - nlist[3]) ** 2 + 
            (nlist[1] - nlist[4]) ** 2) ** 0.5
        # 두 원이 떨어져 있거나 포함하는 상태인 경우
        if nlist[2] + nlist[5] < d or abs(nlist[2] - nlist[5]) > d:
            result = 0
        # 두 원이 외접하거나 내접하는 경우
        elif nlist[2] + nlist[5] == d or abs(nlist[2] - nlist[5]) == d:
            result = 1
        # 그게 아니면 모두 2번 만나므로
        else:
            result = 2
    print(result)
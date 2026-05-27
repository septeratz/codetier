def solution(diffs, times, limit):
    lmin = 1
    lmax = max(diffs)
    answer = lmax
    while lmin <= lmax:
        tmplvl = (lmin + lmax) // 2
        time = times[0]
        for i in range(1, len(diffs)):
            if diffs[i] <= tmplvl:
                time += times[i]
            else:
                time += (times[i] + times[i-1]) * (diffs[i] - tmplvl) + times[i]
        if time <= limit:
            answer = tmplvl
            lmax = tmplvl - 1
        else:
            lmin = tmplvl + 1
    return answer
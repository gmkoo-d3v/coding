def solution(t, p):
    lenp = len(p)
    pp = int(p)
    answer = 0
    
    for i in range(len(t)-lenp+1):
        strs = t[i:i+lenp]
        if int(strs) <= pp:
            answer += 1
    return answer 
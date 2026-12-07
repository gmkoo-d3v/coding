def solution(sides):
    m, n = sorted(sides, reverse = True)
    answer = []

    for i in range(0,m+1):
        if i + n > m:
            answer.append(i)
        
    for j in range(m,m+n):
        if j < m + n:
            answer.append(j)
    answer = set(answer)
    return len(answer)

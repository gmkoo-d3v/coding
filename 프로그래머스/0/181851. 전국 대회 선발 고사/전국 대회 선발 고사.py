def solution(rank, attendance):
    answer = 0
    li = {}
    for eun,(i,j) in enumerate(zip(rank, attendance)):
        if j == True:
            li[i] = eun
    keys = sorted(li)
    
    answer += li[keys[0]] * 10000
    answer += li[keys[1]] * 100
    answer += li[keys[2]] * 1
    return answer
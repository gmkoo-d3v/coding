def solution(picture, k):
    answer = []
    
    for row in picture:
        expand = row.replace(".","." * k).replace('x','x' * k)
        answer.extend([expand] * k)
    
    return answer
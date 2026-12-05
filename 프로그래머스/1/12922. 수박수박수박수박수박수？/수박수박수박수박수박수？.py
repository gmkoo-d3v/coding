def solution(n):
    char = "수박"
    
    a, b = divmod(n,2)
    
    answer = ""
    answer += char*a
    answer += char[:1]*b
    return answer
    
    
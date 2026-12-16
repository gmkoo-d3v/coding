def solution(spell, dic):
    
    for word in dic:
        if len(word) == len(spell) and all(char in word for char in spell):
            return 1
    return 2
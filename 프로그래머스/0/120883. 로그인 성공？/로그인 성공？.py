def solution(id_pw, db):
     
    for idx in range(len(db)):
        if db[idx][0] == id_pw[0] :
            if db[idx][1] == id_pw[1]:
                return f'login'
            return f'wrong pw'
    return f"fail"
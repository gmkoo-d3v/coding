def solution(n):
    d = ''
    while n > 0:
        n, mod = divmod(n, 3)
        d += str(mod)
    return int(d,3)
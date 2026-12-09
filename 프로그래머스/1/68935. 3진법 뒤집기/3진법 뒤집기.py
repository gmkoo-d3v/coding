def solution(n):
    d = ''
    while n > 0:
        n, mod = divmod(n, 3)
        d += str(mod)
    d[::-1]
    a = int(d, 3)
    return a
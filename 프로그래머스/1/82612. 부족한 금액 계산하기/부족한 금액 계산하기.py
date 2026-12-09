def solution(price, money, count):

    
    while count:
        money -= (price * count)
        count -=1
    return 0 if money >= 0 else abs(money)
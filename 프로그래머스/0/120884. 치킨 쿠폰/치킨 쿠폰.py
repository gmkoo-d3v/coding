def solution(chicken):
    answer = 0
    coupon = chicken
    
    while coupon >= 10:
        add, left = divmod(coupon, 10)
        answer += add
        coupon = add + left
    return answer
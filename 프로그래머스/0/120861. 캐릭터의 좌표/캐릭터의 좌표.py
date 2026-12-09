def solution(keyinput, board):
    answer = [0, 0]
    temp = [0, 0]
    
    uplimit, downlimit, leftlimit, rightlimit = (board[1]-1)/2, -(board[1]-1)/2, -(board[0]-1)/2, (board[0]-1)/2
    
    for i in keyinput:
        if i == "left" and answer[0] > leftlimit:
            answer[0] -= 1
        elif i == "right" and answer[0] < rightlimit:
            answer[0] += 1
        elif i == "up" and answer[1] < uplimit:
            answer[1] += 1
        elif i == "down" and answer[1] > downlimit:
            answer[1] -= 1
    return answer
def solution(arr):
    col = len(arr)
    row = len(arr[0])
    
    answer = arr
    
    if col == row: return arr

    elif col < row:
        left = row - col
        left = [[0] * row] * left
        answer = arr + left
    
    elif col > row:
        left = col - row
        for i in range(col):
            arr[i].extend([0] * left)
      
    return answer
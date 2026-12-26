def solution(keyinput, board):
    # mx, my => 경계조건값
    mx,my = board[0]//2,board[1]//2
    x, y = 0, 0
    for i in keyinput:
        if i=="up" and y+1<=my:
            y+=1
        elif i=="down" and y-1>=-my:
            y-=1
        elif i=="right" and x+1<=mx:
            x+=1
        elif i=="left" and x-1>=-mx:
            x-=1
    return x,y
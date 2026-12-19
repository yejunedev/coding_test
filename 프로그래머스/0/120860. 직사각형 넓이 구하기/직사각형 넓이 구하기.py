def solution(dots):
    answer = 0
    xa=[]
    ya=[]
    for x, y in dots:
        xa.append(x)
        ya.append(y)
    xa.sort()
    ya.sort()
    w = xa[-1] - xa[0]
    h = ya[-1] - ya[0] 
    return w*h
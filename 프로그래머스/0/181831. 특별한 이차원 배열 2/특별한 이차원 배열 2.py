def solution(arr):
    n = len(arr)
    m = len(arr[0])
    answer = 1
    impossible = False
    for i in range(n):
        for j in range(m):
            if i==j: continue
            if arr[i][j]!=arr[j][i]:
                impossible = True
                break
        if impossible==True:
            answer = 0
            break
    return answer
def solution(array, n):
    answer = 0
    mn = 100000
    array.sort()
    for a in array:
        d = abs(n-a)
        if mn > d:
            mn = d
    for a in array:
        if abs(n-a)==mn:
            answer = a
            break
    return answer
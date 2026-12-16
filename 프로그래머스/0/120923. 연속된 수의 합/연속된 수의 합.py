def solution(num, total):
    answer = []
    s = num*(num-1)//2
    a = (total-s)//num
    for i in range(num): # 0 ~ num-1
        answer.append(a+i)
    return answer
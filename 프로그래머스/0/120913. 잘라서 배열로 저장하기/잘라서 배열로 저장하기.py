def solution(my_str, n):
    answer = []
    slen = len(my_str)
    for i in range(0,slen,n):
        answer.append(my_str[i:i+n])
    return answer
def solution(s):
    mydic = {}
    for a in s:
        if a not in mydic.keys():
            mydic[a] = 1
        else:
            mydic[a]+=1
    answer=''
    for a in s:
        if mydic[a]==1:
            answer+=a
    answer = list(answer)
    answer.sort()
    return ''.join(answer)
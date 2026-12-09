def solution(quiz):
    answer = []
    
    for i in quiz:
        x=i.replace("=","==")
        if eval(x)==True:
            answer.append("O")
        elif eval(x)==False:
            answer.append("X")
    return answer
def solution(array):
    answer = 0
    ts = ''
    for a in array:
        ts += str(a)
        
    for i in list(ts):
        if i=='7':
            answer+=1
            
        
    return answer
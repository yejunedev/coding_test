def solution(bin1, bin2):
    num1 = int(bin1,2)
    num2 = int(bin2,2)
    num = num1+num2
    arr=[]
    while num>0:
        arr.append(str(num%2))
        num = num//2
    arr = arr[::-1]
    if arr == []:
        answer = '0'
    else:
        answer = ''.join(arr)
    return answer
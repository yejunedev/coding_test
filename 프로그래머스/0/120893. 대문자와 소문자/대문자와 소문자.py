def solution(my_string):
    answer = ''
    a=''
    for i in my_string:
        if i.islower():
            a+=i.upper()
        elif i.isupper():
            a+=i.lower()
    return a
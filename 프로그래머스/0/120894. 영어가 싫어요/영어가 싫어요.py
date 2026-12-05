def solution(numbers):
    pat = {
        "zero":0, "one":1, "two":2, 
        "three":3, "four":4, "five":5,
        "six":6, "seven":7, "eight":8,
        "nine":9
    }
    n = len(numbers)
    answer = ''
    i = 0
    while i<n:
        if numbers[i:i+3] in pat.keys():
            answer += str(pat[numbers[i:i+3]])
            i += 3
        elif numbers[i:i+4] in pat.keys():
            answer += str(pat[numbers[i:i+4]])
            i += 4
        elif numbers[i:i+5] in pat.keys():
            answer += str(pat[numbers[i:i+5]])
            i += 5
        
    return int(answer)
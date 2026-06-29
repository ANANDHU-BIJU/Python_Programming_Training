#Plus One
def plusOne(digits):
    #Traverse from last digit
    n = len(digits)-1
    for i in range(n, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0

    result=[0]*(len(digits)+1)
    result[0]=1
#main
digit=[1,2,3]
print(plusOne(digit))

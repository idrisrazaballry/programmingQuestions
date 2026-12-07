'''Check given number is perfect number or not
Perfect number means the sum of divisor of that is must be equal to that number only
E.g., 6 and divisor of 6 is 1,2,3 and their sum 1+2+3 = 6'''

n = int(input("Enter the number: "))
res = 0
for i in range(1, n):
    if n%i == 0:
        res += i
if res == n:
    print(n, "is perfect number")
else:
    print(n, "is not perfect number")

''' output:
i. n = 6
   6 is perfect numbmer

ii. n = 21
    21 is not perfect number
'''

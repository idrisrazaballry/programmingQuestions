''' Write a python programm to find repeated numbers in given series of numbers '''

n = int(input())
l = []
while n!=0:
  rem = n%10
  if rem in n:
    l = rem
print(l)


#Output
1. n = 15772621
   [1, 2]

2. n = 10057788
   [0, 7, 8]

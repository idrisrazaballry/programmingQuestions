'''Sum of even numbers of digits of number'''

n = int(input())
sum = 0 
while n!=0:
  rem = n%10
  if rem%2 == 0:
    sum += rem
  n = n//10
print(sum)

Output:
n = 1234567890
20 (2+4+6+8)

n = 15768924
20 (6+8+2+4)

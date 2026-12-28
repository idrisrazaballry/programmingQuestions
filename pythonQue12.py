''' Write a programm to check whether the given number is Prime or Not '''

 '''a prime number is defined as an integer greater than 1 (n > 1) that returns a non-zero remainder (n % i != 0) when divided by any integer i between 2 and n - 1.'''

n = int(input())
count = 0
loc = 0
for i in range(2, n//2+1):
 loc+=1
 if n%i == 0:
  count += 1
  break
if count == 0:
 print("Prime number")
else:
 print("Not prime number")
        
# Output
1. 2
   Prime number

2. 7
   Prime number

3. 9
   Not Prime number

4. 0
   Not Prime number

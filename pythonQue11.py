''' Write apython programm to find whether the given number is Duck number or not '''

# A Duck number is a positive whole number that contains at least one zero (0), as long as the zero is not at the very beginning of the number.

n = int(input())
flag = False
while n!=0:
  dig = n%10
  if dig == 0:
    flag = True
    break
  n = n//10
if flag:
  print("Duck number")
else:
  print("Not Duck number")

# Output
1. n = 3210
   Duck Number

2. n = 0123
   Not Duck Number

3. n = 0809
   Duck Number (Even though it starts with a zero, it has another zero inside the number after the first non-zero digit.)

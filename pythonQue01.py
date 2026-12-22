''' Disarium Number'''
n = 175
t1 = n
t2 = n
res = n
while n != 0:
  count += 1
  n = n//10
while t1 != 0:
  rem = t1 % 10
  res = res+rem**count
  count = count - 1
  t1 = t1 //10
if res == t2:
  print("Disarium")
else:
  print("Disarium number")

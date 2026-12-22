'''  Write a program to find the frequency of new or find the occurence of each nuumber from number digits'''

n = int(input("Enter the number: "))
d1 = {}

while n!=0:
    rem = n%10
    if rem not in d1:
        d1[rem] = 1
    else:
        d1[rem] += 1
for k,v in d1.items():
    print(k, '-->', v)

Output -->
Enter the number : 123547899874563210
1 --> 2
2 --> 2
3 --> 2
4 --> 2
5 --> 2
6 --> 2
7 --> 2
8 --> 2
9 --> 2
0 --> 1

'''
# When we enter 0 at first then it counts

num_str = input("Enter the number: ")
d1 = {}

for ch in num_str:

  # Check that the character is a digit (ignores '-' or spaces)
  
  if ch.isdigit():
    digit = int(ch)
    if digit not in d1:
      d1[digit] = 1
    else:
      d1[digit] += 1

for k, v in d1.items():
  print(k, '-->', v)'''

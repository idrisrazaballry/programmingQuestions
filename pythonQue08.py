'''Take input from user, print number is even or odd not using if keyword'''
a = int(input())
l = ['even','odd']
print(l[0])
print(l[1])

res = l[a%2]
print(res)

'''
# Logic in single line

print(['even', 'odd'][int(input())%2])
'''
# Output
a = 4
even

a = 5
odd

''' Addition of two numbers without using '+' or '-' signs'''

a = int(input())
b = int(input())

v1 = 'A'*a
v2 = 'B'*b
res = f'{v1} {v2}'

print(len(res))

# Output
• Input a: 3
• Input b: 4
• What happens behind the scenes: v1 becomes 'AAA', v2 becomes 'BBBB', and res combines them into 'AAABBBB'.
• Output: 7

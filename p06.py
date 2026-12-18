'''Find the super digits of given number'''
n = int(input("Enter the number :"))

# o(1) complexcity
if n == 0: 
    print("Super digit : 0")
else:
    print("Super digit:", 1+(n-1)%9)

while n>=10:
    sum = 0
    while n!=0:
        rem = n%10
        sum += rem
        n//=10
    n = sum
print("Super digit:", n)

''' convert decimal to binary '''
n = int(input("Enter the decimal number: "))
b1 = 0
temp = 1

while n!=0:
    rem = n%2
    b1=b1+temp*rem
    temp=temp*10
    n//=2
print(b1)

# Output
Enter the decimal number: 123
1111011

Enter the decimal number: 58
111010

'''Find the Second Largest Number in an Array'''
def second_largest(nums):
    first = second = float('-inf')
    for num in nums:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    return second

numbers = [12, 35, 1, 10, 34, 1]
print("Second largest number:", second_largest(numbers))

Output:
Second largest number: 34

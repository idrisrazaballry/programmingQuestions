''' Reverse a String (Without Built-in Reverse Functions) '''
def reverse_string(text):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text

sample = "Interview"
print("Reversed:", reverse_string(sample))

Output
Reversed: weivretnI

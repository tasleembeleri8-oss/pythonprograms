word=input("enter a word:")
vowels="aeiouAEIOU"
result=""
for letter in word:
    if letter not in vowels:
        result=result+letter
print("Output:",result)        
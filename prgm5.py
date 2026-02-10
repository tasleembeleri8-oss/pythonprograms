sentence=input("Enter the sentence:")
words=sentence.split()
result=[""]*len(words)
for word in words:
    for char in word:
        if char.isdigit():
            position=int(char)
            correct_word=word.replace(char,"")
            result[position]=correct_word
final_sentence=" ".join(result)
print("Output:",final_sentence)  
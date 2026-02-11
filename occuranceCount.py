#write a code to print occurance of chars in a string"
s=input("Enter a string:")
occurence={}
for char in s:
    if char in occurence:
        occurence[char]+=1
    else:
        occurence[char]=1
print("Occurence of characters in the string:")
for char,count, in occurence.items():
    print(f"{char}:{count}") 
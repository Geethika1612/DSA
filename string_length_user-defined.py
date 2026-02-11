words=input("Enter a list of words seperated by spaces: ").split()
result=max(words,key=len)
print("The shortest word is:",result)
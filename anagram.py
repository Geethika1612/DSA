'''
Anagram words:
listen and silent
earth and heart
god and dog
Write a code to check weather the given string is anagram or not.
tom riddle anagram means anagram in sentence
'''

s1=input("Enter the first string: ").replace(" ","").lower()
s2=input("Enter the second string: ").replace(" ","").lower()
if sorted(s1)==sorted(s2):
    print("The given strings are anagram")
else:
    print("Not an anagram")
#Write a program to print Longest Palindromic SubSequence in a given string 
'''
input="babad"
output="bab" or "aba"
'''
s=input("Enter a string:")
res=""
for i in range(len(s)):
    for j in range(i,len(s)):
        sub=s[i:j+1]
        if sub==sub[::-1] and len(sub)>len(res):
            res=sub
print("Longest Plaindromic SubSequence is: ", res)
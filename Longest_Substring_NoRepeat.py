#Program to print longest substring without repaeting characters
#Example: "abcabcbb"
s=input("Enter the string:")
seen=set()
start=0
max_length=0
for end in range(len(s)):
    while s[end] in seen:
        seen.remove(s[start])
        start+=1
    seen.add(s[end])
    max_length=max(max_length,end-start+1)
print("length of longest substring:",max_length)
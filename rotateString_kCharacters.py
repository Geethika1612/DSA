#Program to rotate a string by k characters to the right
'''input: abcd k=1
output: dabc'''
s1=input("Enter a string:")
k=int(input("Enter the number of characters to rotate:"))
for i in range(k):
    s1=s1[-1]+s1[:-1]
print("Rotated string:",s1)
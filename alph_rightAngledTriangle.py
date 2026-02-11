#Write a code to make alphabets in right angled triangle shape
#lexographical pattern
ch=65
for i in range(1,8):
    for j in range(i):

        if ch<=98:
            print(chr(ch),end=" ")
            ch+=1
    print()

''' write a code to find the maximum occured in array data structure
 and return the element'''

arr=list(map(int,input().split()))
count=0
freq={}
for x in arr:
    freq[x] =freq.get(x,0)+1
max_element=max(freq,key=lambda x:freq[x])
print(max_element)
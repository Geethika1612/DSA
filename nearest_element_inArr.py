#find the nearest element in an array
arr=list(map(int,input().split()))
target=int(input())
near=arr[0]
for i in arr:
    if abs(i-target)<abs(near-target):
        near=i
print(near)


'''
input: 10 20 30 50
tar=22
output:20
at 10 value-(10-22)<(10-20)
12<10      false so next iteration
at 20 value-(20-22)<(10-22)
2<10         true so print 20 as output
'''
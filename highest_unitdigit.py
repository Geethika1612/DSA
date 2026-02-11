nums=list(map(int,input().split()))
result=max(nums,key=lambda x:x%10)
print(result)
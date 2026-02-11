#second largest element with negative values with normalising
nums=list(map(int,input().split()))
largest=max(nums,key=abs)
nums.remove(largest)
sl=max(nums,key=abs)
print(sl)
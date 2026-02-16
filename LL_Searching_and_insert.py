# Write a code to preform search operation in a single linked list




class node:
    def __init__(self,data):
        self.data=data
        self.next=None
def insert_at_end(head,value):
    new_node=node(value)
    if head is None:
        return new_node
    temp =head
    while temp.next:
        temp=temp.next
    temp.next=new_node
    return head
def print_list(head):
    temp=head
    while temp:
        print(temp.data,end="->")
        temp=temp.next
    print("Tail")
def search(head,key):
    pos=1
    temp=head
    while temp:
        if temp.data==key:
            return pos
        temp=temp.next
        pos+=1
    return -1


head=None
n=int(input("Enter a num:"))
for i in range(n):
    val=int(input("Enter a value:"))
    head=insert_at_end(head,val)
key=int(input("Enter value to serach:"))
p=search(head,key)
if p!=-1:
    print("Element found at position",p)
else:
    print("Not Found")


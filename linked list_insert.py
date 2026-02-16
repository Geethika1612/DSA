'''
Linked List: 
1) Linear datatype where the data is inter linked btw the data
- The entire data(block) is called a "NODE"
- Connectivity of n Nodes from head to tail is called Linked List
'''


'''
create a node in linked list :
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
'''

# Write a code to preform insertion operation in a single linked list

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



head=None
n=int(input("Enter a num:"))
for i in range(n):
    val=int(input("Enter a value:"))
    head=insert_at_end(head,val)
print("Single Linked list:",print_list(head))

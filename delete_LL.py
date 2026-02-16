# Write a code to preform deletion operation in a single linked list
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
def delete_end(head):
    if head is None:    #list empty
        print("List Empty")
        return None
    if head.next is None:   #single element
        return None
    temp=head
    while temp.next.next:
        temp=temp.next
    temp.next=None
    return head


def print_list(head):
    temp=head
    while temp:
        print(temp.data,end="->")
        temp=temp.next
    print("Tail")



head=None
n=int(input("Enter a num of nodes to insert:"))
for i in range(n):
    val=int(input("Enter a value:"))
    head=insert_at_end(head,val)
print("Original Linked list:",print_list(head))
head=delete_end(head)
print("After Deletion:",print_list(head))

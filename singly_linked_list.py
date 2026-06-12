# Implement singly linked list

# Define a node in the linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Function to insert a new node at the beginning of the list
def insertAtFront(head, x):
    newNode = Node(x)
    newNode.next = head
    return newNode

# Given the head of a list and an int, appends
# a new node at the end and returns the head.
def insertAtEnd(head, y):
    # Create a new node
    newNode = Node(y)
    # If the Linked List is empty, make
    # the new node as the head and return
    if head is None:
        return newNode
    # Store the head reference in a temporary variable
    last = head
    # Traverse till the last node
    while last.next is not None:
        last = last.next
    # Change the next pointer of the last node to point to the new node
    last.next = newNode
    # Return the head of the list
    return head

def insertPos(head, pos, z):
    if pos < 1:
        return head
    # head will change if pos = 1
    if pos == 1:
        newNode = Node(z)
        newNode.next = head
        return newNode
    curr = head
    # Traverse to the node just before the new node
    for i in range(1, pos-1):
        if curr is None:
            return head
        curr = curr.next
    # If position is greater than number of nodes
    if curr is None:
        return head
    newNode = Node(z)
    # update the next pointers
    newNode.next = curr.next
    curr.next = newNode
    return head

# Function to traverse the linked list
def traverseList(head):
    if head is None:
        print()
        return
    print(head.data,end="")
    if head.next is not None:
        print("->", end="")
    traverseList(head.next)

#Function to print list
def printlist(head):
    current = head
    while current:
        print(current.data, end = "->")
        current = current.next
    print("None")

if __name__ == "__main__":
    head = Node(10)
    head.next = Node(20)
    head.next.next = Node(30)
    head.next.next.next = Node(40)


    head = insertPos(head, 2, 15)
    head = insertAtFront(head, 1)
    head = insertAtEnd(head, 50)
    printlist(head)
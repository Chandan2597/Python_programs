# Linked list implementation
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Create nodes
node1 = Node(15)
node2 = Node(3)
node3 = Node(70)
node4 = Node(90)

# Link the nodes
node1.next = node2
node2.next = node3
node3.next = node4

# Head points to node1
head = node1

current = head
while current:
    print(current.data, end=" -> ")
    current = current.next
print("None")
class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
class Doubly:
    def __init__(self):
        self.head=None
    def insert_at_beginning(self, data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        new_node.next=self.head
        self.head.prev=new_node
        self.head=new_node
    def insert_at_end(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node   
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
        new_node.prev=temp
    # insert a node after a node
    def insert_after_node(self, target_data, data):
        temp=self.head
        while temp.data!=target_data:
            temp=temp.next
        new_node=Node(data)
        new_node.next=temp.next
        new_node.prev=temp
        if temp.next:
            temp.next.prev = new_node
        temp.next=new_node
    # insert at a node before
    def insert_before_node(self, target_data, data):
        temp=self.head
        while temp.data!=target_data:
            temp=temp.next
        new_node=Node(data)
        new_node.next=temp
        new_node.prev=temp.prev
        if not temp:
            print("target node is not found.")
        if temp.prev:
            temp.prev.next=new_node
        temp.prev=new_node
    # delete a node at beginning
    def delete_at_beginning(self):
        if self.head is None:
            print("Empty")
            return
        self.head=self.head.next
        if self.head:
            self.head.prev=None
    def delete_at_end(self):
        if self.head is None:
            print("Empty")
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        if temp.next is None:
            temp.prev.next=None
    def traverse_forward(self):
        if self.head is None:
            print("Empty")
            return
        temp=self.head
        while temp:
            print(temp.data,end="<-->")
            temp=temp.next
        print("None")
    def traverse_backward(self):
        if self.head is None:
            print("Empty")
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        while temp:
             print(temp.data,end="<-->")
             temp=temp.prev
        print("None")
        
dl=Doubly()
dl.insert_at_beginning(10)
dl.insert_at_end(30)
dl.insert_after_node(10, 40)
dl.insert_before_node(10, 50)
#dl.delete_at_beginning()
#dl.delete_at_end()
dl.traverse_forward()
dl.traverse_backward()
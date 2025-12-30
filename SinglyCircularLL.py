class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class SinglyCircularLL:
    def __init__(self):
        self.head=None
    def insert_at_beginning(self, data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            new_node.next=self.head
        temp=self.head
        while temp.next!=self.head:
            temp=temp.next
        temp.next=new_node
        new_node.next=self.head
        self.head=new_node
    def insert_at_end(self, data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            new_node.next=self.head
        temp=self.head
        while temp.next!=self.head:
            temp=temp.next
        temp.next=new_node
        new_node.next=self.head
    def insert_after_node(self, target_data, data):
        if self.head is None:
            print("empty")
            return
        
        temp = self.head
        while True:
            if temp.data == target_data:
                break
            temp = temp.next
            if temp == self.head:  
                print("Target data not found.")
                return
        
        new_node = Node(data)
        new_node.next = temp.next 
        temp.next = new_node
    def insert_before_node(self, target_data, data):
        new_node=Node(data)
        if self.head is None:
            print("empty")
            return
        if self.head.data==target_data:
            self.insert_at_beginning(data)
            return
        temp=self.head
        while temp.next.data==target_data:
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node
        
    def display(self):
        if self.head is None:
            print("Empty")
            return
        temp=self.head
        while True:
            print(temp.data, end="->")
            temp=temp.next
            if temp==self.head:
                break
        print("(back to head)")
        
scll=SinglyCircularLL()
scll.insert_at_beginning(10)
scll.insert_at_beginning(20)
scll.insert_at_end(30)
scll.insert_at_end(40)
scll.insert_after_node(10, 50)
scll.insert_before_node(20, 60)
scll.display()
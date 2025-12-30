class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head = None
    # insert node at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    # insert node at end
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head=new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
    # insert node after a node
    def insert_after(self, target_data, new_data):
        new_node=Node(new_data)
        if self.head is None:
            self.head=new_node
            return
        temp = self.head
        while temp.data!=target_data:
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node
    # insert node at before a node
    def insert_before(self, target_data, new_data):
        if self.head is None:
            print("LinkedList is Empty")
            return
        new_node = Node(new_data)
        if self.head.next == target_data:
            new_node.next = self.head
            self.head=new_node
            return
        temp = self.head
        while temp.next.data!=target_data:
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node
    # delete a node at beginning
    def delete_at_beginning(self):
        if self.head is None:
            print("Empty")
            return
        self.head=self.head.next
    # delete a node at end
    def delete_at_end(self):
        if self.head is None:
            print("Empty")
            return
        if self.head.next is None:
            self.head=None
            return
        temp=self.head
        while temp.next.next:
            temp=temp.next
        temp.next=None
    #delete a node at middle
    def delete_at_middle(self,target_data):
        if self.head is None:
            print("Empty")
            return
        if self.head.data is target_data:
            self.head=self.head.next
            return
        temp=self.head
        while temp.next.data==target_data:
            temp=temp.next
        temp.next = None
    # print the linked list
    def display(self):
        if self.head is None:
            print("Empty")
        temp = self.head
        while temp:
            print(temp.data,end="->")
            temp = temp.next
        print("None")
    
    
                
l=LinkedList()
l.insert_at_beginning(10)
l.insert_at_beginning(20)
l.insert_at_end(30)
#l.insert_after(20,40)
#l.insert_before(30,50)
#l.delete_at_beginning()
#l.delete_at_end()
l.delete_at_middle(10)
l.display()
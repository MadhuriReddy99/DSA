class Stack:
    def __init__(self):
        self.stack=[]
    def push(self, data):
        return self.stack.append(data)
    def isempty(self):
        return len(self.stack)==0
    def pop(self):
        if self.isempty():
            return "stack is empty."
        else:
            return self.stack.pop()
    def peek(self):
        if self.isempty():
            return "stack is empty."
        else:
            return self.stack[-1]
    def display(self):
        if self.isempty():
            return "stack is empty."
        else:
            print("stack elements: ",self.stack)
s=Stack()
s.push(1)
s.push(2)
s.push(3)
s.display()
s.pop()
s.display()
top_element=s.peek()
print(top_element)
check=s.isempty()
print(check)
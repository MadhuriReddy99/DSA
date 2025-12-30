class Stack:
    def __init__(self):
        self.stack=[]
    def push(self, data):
        return self.stack.append(data)
    def isempty(self):
        return len(self.stack)==0
    def pop(self):
        if self.isempty():
            return "Stack is Empty."
        else:
            return self.stack.pop()
    def peek(self):
        if self.isempty():
            return "Stack is Empty."
        else:
            return self.stack[-1]
    def display(self):
        if self.isempty():
            return "Stack is empty"
        else:
            return self.stack
s=Stack()
while True:
    print("\n choose any operation.")
    print("1. push")
    print("2. pop")
    print("3. peek")
    print("4. isempty")
    print("5. diplay")
    print("6. exit")
    select=int(input("select an operation from (1-6):"))
    if select==1:
        data=int(input("Enter a value: "))
        s.push(data)
    elif select==2:
        print("popped element:",s.pop())
    elif select==3:
        print("top element: ",s.peek())
    elif select==4:
        print("is stack empty?",s.peek())
    elif select==5:
        print("stack elements: ", s.display())
        break
    else:
        print("Invaild operation.")
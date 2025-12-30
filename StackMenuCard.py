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
            return self.stack
s=Stack()
while True:
    print("\nChoose an operation:")
    print("1. push")
    print("2. pop")
    print("3. peek")
    print("4. isempty")
    print("5. display")
    print("6. exit")
    
    select=int(input("Select your operation (1-6): "))
    if select==1:
        data=int(input("Enter a value: "))
        s.push(data)
    elif select==2:
        print("Popped element:",s.pop())
    elif select==3:
        print("Top element:",s.peek())
    elif select==4:
        print("Is stack empty?",s.isempty())
    elif select==5:
        print("stack elements:",s.display())
        break
    else:
        print("Invaild selection, please try again.")
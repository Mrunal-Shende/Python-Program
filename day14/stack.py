#stack
class Stack:
    def __init__(self):
        self.items = []
    
    def append_stack(self, data):
        self.items.append(data)

    def is_Empty(self):
        return len(self.items) == 0
    
    def peek_stack(self):
        if not Stack.is_Empty(self):
            return self.items[-1]
        else:
            print("Stack is empty")

    def pop_stack(self):
        if not Stack.is_Empty(self):
            return self.items.pop()
        else:
            print("Stack is empty")

    def display(self):
        print(f"Stack: {self.items}")

stk = Stack()

stk.append_stack(10)
stk.append_stack(20)
stk.display()
stk.pop_stack()
stk.display()
        
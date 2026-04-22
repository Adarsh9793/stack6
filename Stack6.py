# Infix to Postfix conversion using Stack implemented with Linked List
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class Stack:
    def __init__(self):
        self.head = Node("head")  # dummy head node
        self.size = 0

    def getSize(self):
        return self.size
    
    def isEmpty(self):
        return self.size == 0

    def push(self, val):
        temp = Node(val)
        temp.next = self.head.next
        self.head.next = temp
        self.size += 1
    
    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        remove = self.head.next
        self.head.next = self.head.next.next
        self.size -= 1
        return remove.val   # return value, not Node
    
    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        return self.head.next.val   # return value, not Node
    

def getPriority(operation):
    if operation == "*" or operation == "/":
        return 1
    return 0

def infixToPostfix(givenStr):
    ans = ""
    ops = ["+", "-", "*", "/"]
    myStack = Stack()
    for i in givenStr:   # iterate over each character
        if i in ops:
            while not myStack.isEmpty() and getPriority(i) <= getPriority(myStack.peek()):
                ans += myStack.pop()
            myStack.push(i)
        else:
            ans += i
    while not myStack.isEmpty():
        ans += myStack.pop()
    return ans

# Test
givenStr = "1*2+3-4/5"   # pass as string
print(infixToPostfix(givenStr))
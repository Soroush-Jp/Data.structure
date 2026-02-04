# %% 

# Stack  پشته

class Stack ():

    def __init__ (self, limit = 100):
        self.st = []
        self.lim = limit
    
    def push (self, x):
        if len (self.st) >= self.lim :
            print("Stack is full! ")
        
        else :
            self.st.append(x)
        
    def pop (self):
        if len (self.st) == 0 :
            print("Stack is already empty! ")
        
        else :
            return self.st.pop()
    
    def peek (self):
        if len (self.st) == 0 :
            print("Stack is already empty! ")
        
        else :
            return self.st[-1]
    
    def is_Full (self): 
        return len(self.st) == self.lim  
    def is_Empty (self):
        return len(self.st) == 0
    
    def show (self):
        print(f"Stack : {self.st}")
    
    def find (self, x):
        if len (self.st) == 0 :
            print("Stack is already empty! ")
            return -1

        for search in self.st:
            if search == x :
                c = self.st.index(x)
                print(c) 
            
            else:
                continue

s = Stack (10)

for i in range (1, 11):
    s.push(i)
